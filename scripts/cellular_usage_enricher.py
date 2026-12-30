"""Stage-1 Cellular Sheet Formula Normalizer, Composition DAG & Cron+Event Hybrid Usage Enricher (<= 124 LOC)."""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

SKIP_SCAN_DIRS = {".git", "node_modules", "vendor", "dist", ".next", "__pycache__", "Library", "build", "target", "catalog", "ledger"}
CODE_EXTS = {".py", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".go", ".sol", ".php", ".cs", ".yml", ".yaml"}
HIGH_FREQ_REPOS = {"security-http3-api": 240, "ai-mcp-server": 180, "world-3d-server": 200, "sso-core": 160, "core-microservices": 150, "github-bale-router": 144, "code-graph": 96, "task-hub": 144, "ci-actions": 96, "audit-engine": 48}


def normalize_sheet_formula(formula: str) -> str:
    txt = str(formula or "").strip()
    if txt.startswith("'="):
        txt = txt[1:]
    return re.sub(r"\s+", " ", txt)


def compute_formula_fingerprint(formula: str) -> str:
    return hashlib.sha256(normalize_sheet_formula(formula).encode("utf-8")).hexdigest()


def build_code_callsite_index(org_root: Path, active_repos: list[str], anchors: list[str]) -> dict[str, int]:
    uniq = sorted({a.strip() for a in anchors if a and len(a.strip()) >= 3})
    counts: dict[str, int] = {a: 0 for a in uniq}
    if not uniq or not org_root.is_dir():
        return counts
    pats = {a: re.compile(rf"\b{re.escape(a)}\b") for a in uniq}
    for slug in active_repos:
        rdir = org_root / slug
        if not rdir.is_dir():
            continue
        for fp in rdir.rglob("*"):
            if any(p in SKIP_SCAN_DIRS for p in fp.parts) or not fp.is_file() or fp.suffix.lower() not in CODE_EXTS:
                continue
            try:
                txt = fp.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for a, pat in pats.items():
                if a in txt:
                    counts[a] += len(pat.findall(txt))
    return counts


def _hybrid_cron_and_event_rate(cron_str: str, trig_str: str) -> int:
    c, t = cron_str.strip().lower(), trig_str.strip().lower()
    cron_n = 0 if c in ("", "none", "n/a") else (288 if "*/5" in c else (144 if "*/10" in c or "10" in c else (96 if "*/15" in c else (48 if "*/30" in c or "30" in c else (24 if "0 *" in c or "hour" in c else (4 if "*/6" in c else 2))))))
    ev_n = (60 if any(k in t for k in ("worker", "webhook", "fetch", "rpc", "http")) else 0) + (18 if "pull_request" in t or "workflow_call" in t else 0) + (14 if "push" in t or "repository_dispatch" in t else 0) + (16 if "issue" in t or "discussion" in t else 0) + (12 if "onedit" in t or "apps" in t or "sheet" in t else 0) + (4 if "workflow_dispatch" in t else 0)
    return max(6, cron_n + ev_n)


def resolve_automation_cadence_map(org_root: Path) -> dict[str, int]:
    p = org_root / "task-hub" / "ledger" / "automations-registry.json"
    cad: dict[str, int] = dict(HIGH_FREQ_REPOS)
    if not p.is_file():
        return cad
    try:
        doc = json.loads(p.read_text(encoding="utf-8"))
    except ValueError:
        return cad
    items = doc.get("items") or doc.get("automations") or doc.get("rows") or []
    fleet_bonus = 0
    for it in items:
        if not isinstance(it, dict):
            continue
        host = str(it.get("host_repo") or it.get("repo") or it.get("target_repo") or "").replace("WORLD-OF-METARANG/", "").strip()
        rate = _hybrid_cron_and_event_rate(str(it.get("cron_schedule_utc") or it.get("schedule") or ""), str(it.get("trigger_events") or it.get("trigger") or ""))
        if host.upper().startswith("ALL-"):
            fleet_bonus += max(4, rate // 4)
        elif host:
            cad[host] = cad.get(host, 12) + rate
    if fleet_bonus:
        for k in list(cad):
            cad[k] += fleet_bonus
        cad["__fleet_default__"] = 16 + fleet_bonus
    return cad


def enrich_stage1_fields(
    spec: dict[str, Any], base_entry: dict[str, Any], callsite_counts: dict[str, int], cadence_map: dict[str, int]
) -> dict[str, Any]:
    plane = str(spec.get("execution_plane") or "CODE_AST")
    repo = base_entry["source_repo"]
    sym = base_entry["symbol_name"]
    s_line, e_line = base_entry["start_line"], base_entry["end_line"]
    src_or_tab = str(spec.get("source_repo_or_tab") or repo)
    live_ref = str(spec.get("live_formulatext_ref") or ("CODE_AST_ONLY" if plane == "CODE_AST" else ""))
    if plane == "SHEET_CELL_FORMULA":
        sym_or_rng = str(spec["symbol_or_cell_range"])
        c_formula = str(spec["canonical_formula"])
        fp = compute_formula_fingerprint(c_formula)
        base_entry["sha256_ast_fingerprint"] = fp
        inst = int(spec["active_instances_count"])
        hybrid_cycles = int(spec.get("hybrid_daily_cycles") or (48 + 144))
        daily = int(spec.get("daily_exec_estimate") or (inst * hybrid_cycles))
    else:
        default_rng = f"{base_entry['file_path']}::{sym} (L{s_line}-L{e_line})"
        if plane == "HYBRID_DUAL_LOCKED" and live_ref and live_ref != "CODE_AST_ONLY":
            default_rng = f"{base_entry['file_path']}::{sym} <-> {live_ref}"
        sym_or_rng = str(spec.get("symbol_or_cell_range") or default_rng)
        c_formula = str(spec.get("canonical_formula") or f"AST[{base_entry['language']}]: {sym} @ T={base_entry['time_complexity']}, S={base_entry['space_complexity']}")
        fp = base_entry["sha256_ast_fingerprint"]
        raw_hits = max(1, int(callsite_counts.get(spec.get("symbol_anchor", sym), 0) or callsite_counts.get(sym, 0) or 1))
        inst = raw_hits + int(spec.get("sheet_linked_cells", 0))
        base_freq = int(cadence_map.get(repo, cadence_map.get("__fleet_default__", 28)))
        daily = int(spec.get("daily_exec_estimate") or (inst * base_freq))
    logic_note = str(spec.get("logic_summary_en_fa") or (base_entry["invariants"][0] if base_entry.get("invariants") else ""))
    title_logic = str(spec.get("title_and_logic_fa_en") or f"{base_entry['title_en']} | {base_entry['title_fa']} — {logic_note}")
    dag = str(spec.get("composition_dag") or f"{src_or_tab}:{sym} -> Downstream Consumers ({repo} / CI & Runtime Mesh)")
    base_entry.update({
        "execution_plane": plane, "source_repo_or_tab": src_or_tab, "symbol_or_cell_range": sym_or_rng,
        "title_and_logic_fa_en": title_logic, "canonical_formula": c_formula,
        "live_formulatext_ref": live_ref if live_ref else "CODE_AST_ONLY", "composition_dag": dag,
        "active_instances_count": inst, "daily_exec_estimate": daily, "sha256_fingerprint": fp,
    })
    return base_entry
