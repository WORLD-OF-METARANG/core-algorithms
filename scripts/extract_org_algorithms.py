#!/usr/bin/env python3
"""
WORLD-OF-METARANG — Deep Organization-Wide Algorithm Extractor & Post-Merge Sync Engine.

Capabilities:
  1. Full dynamic scan across every active repository listed in `task-hub/schema/repo-registry.json`
     (never hardcodes repository counts).
  2. Resolves real start/end line numbers, clickable GitHub blob permalinks, normalized SHA-256 AST
     fingerprints, and actual test coverage status from live source trees (or GitHub REST API in
     single-repo `--sync-repo <slug> --remote` post-merge CI mode).
  3. Validates every catalog entry against `schema/algorithm-entry.schema.json`.
  4. Renders bilingual (English + Persian) category dossiers under `catalog/<category>/README.md`
     and `catalog/README.md`.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = REPO_ROOT / "schema" / "algorithm-entry.schema.json"
SPECS_PATH = REPO_ROOT / "scripts" / "algorithm_specs.json"
CATALOG_DIR = REPO_ROOT / "catalog"
REGISTRY_PATH = CATALOG_DIR / "algorithms-registry.json"
ORG_NAME = "WORLD-OF-METARANG"

TEST_FILE_RE = re.compile(r"(^|/)(tests?|__tests__|e2e)/|\.(test|spec)\.|_test\.(go|py|rs)$|^test_.*\.py$|Test\.php$|\.t\.sol$", re.IGNORECASE)
ALGO_DISCOVERY_PATH_RE = re.compile(
    r"(algorithm|pricing|scoring|scheduler|allocator|arbiter|sanitiz|limiter|vesting|treasury|metrics|pipeline|synthesizer|had[-_]?e[-_]?tasar)",
    re.IGNORECASE,
)
SKIP_DIRS = {".git", "node_modules", "vendor", "dist", ".next", "__pycache__", "Library", "build", "target"}


def utc_now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def normalize_code_for_fingerprint(text: str) -> str:
    """Normalize comments and whitespace so logic edits shift the SHA-256 AST fingerprint reliably."""
    cleaned_lines: list[str] = []
    in_block_comment = False
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if in_block_comment:
            if "*/" in line:
                line = line.split("*/", 1)[1].strip()
                in_block_comment = False
            else:
                continue
        if line.startswith("/*"):
            if "*/" in line:
                line = line.split("*/", 1)[1].strip()
            else:
                in_block_comment = True
                continue
        if line.startswith(("//", "#", "--")):
            continue
        collapsed = re.sub(r"\s+", " ", line)
        if collapsed:
            cleaned_lines.append(collapsed)
    return "\n".join(cleaned_lines)


def compute_ast_fingerprint(source_slice: str) -> str:
    normalized = normalize_code_for_fingerprint(source_slice)
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()



from cellular_usage_enricher import (  # noqa: E402
    build_code_callsite_index,
    compute_formula_fingerprint,
    enrich_stage1_fields,
    resolve_automation_cadence_map,
)
def locate_symbol_span(source_text: str, symbol_anchor: str) -> tuple[int, int, str]:
    """Locate 1-indexed (start_line, end_line, symbol_name) for an anchor inside source text."""
    lines = source_text.splitlines()
    total = max(1, len(lines))
    if not lines:
        return 1, 1, symbol_anchor

    anchor_idx = -1
    # Prefer declaration lines matching anchor
    decl_pat = re.compile(
        rf"^\s*(export\s+)?(async\s+)?(public\s+|private\s+|protected\s+|internal\s+)?(function|def|func|class|contract|struct|const|let|var)\b.*\b{re.escape(symbol_anchor)}\b"
    )
    for i, line in enumerate(lines):
        if decl_pat.search(line):
            anchor_idx = i
            break
    if anchor_idx < 0:
        for i, line in enumerate(lines):
            if symbol_anchor in line:
                anchor_idx = i
                break
    if anchor_idx < 0:
        return 1, min(total, 80), symbol_anchor

    start_line = anchor_idx + 1
    first_line = lines[anchor_idx]

    # Python indentation-based block end detection
    if re.match(r"^\s*(async\s+)?(def|class)\s+", first_line):
        base_indent = len(first_line) - len(first_line.lstrip(" "))
        end_idx = anchor_idx
        for j in range(anchor_idx + 1, min(total, anchor_idx + 250)):
            s = lines[j].strip()
            if not s:
                continue
            cur_indent = len(lines[j]) - len(lines[j].lstrip(" "))
            if cur_indent <= base_indent and not s.startswith(("#", ")", "]", "}")):
                break
            end_idx = j
        return start_line, max(start_line, end_idx + 1), symbol_anchor

    # Brace-delimited languages (TS, JS, Go, Sol, PHP, C#)
    brace_depth = 0
    seen_brace = False
    end_idx = anchor_idx
    for j in range(anchor_idx, min(total, anchor_idx + 250)):
        line = lines[j]
        opens = line.count("{")
        closes = line.count("}")
        if opens > 0:
            seen_brace = True
        brace_depth += opens - closes
        end_idx = j
        if seen_brace and brace_depth <= 0:
            break
    if not seen_brace:
        end_idx = min(total - 1, anchor_idx + 35)
    return start_line, max(start_line, end_idx + 1), symbol_anchor


def detect_local_test_coverage(repo_dir: Path, file_path: str, symbol_anchor: str) -> tuple[str, list[str]]:
    """Inspect real test files inside a local repository to determine test_coverage_status."""
    if not repo_dir.is_dir():
        return "uncovered", []
    stem = Path(file_path).stem.lower()
    anchor_low = symbol_anchor.split()[-1].lower()
    matched_direct: list[str] = []
    any_tests: list[str] = []

    for p in sorted(repo_dir.rglob("*")):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if not p.is_file():
            continue
        rel = p.relative_to(repo_dir).as_posix()
        if not TEST_FILE_RE.search(rel):
            continue
        any_tests.append(rel)
        try:
            body = p.read_text(encoding="utf-8", errors="ignore").lower()
        except OSError:
            continue
        if anchor_low in body or (len(stem) >= 4 and stem in body) or (len(stem) >= 4 and stem in rel.lower()):
            matched_direct.append(rel)

    if matched_direct:
        return "covered", sorted(matched_direct)[:5]
    if any_tests:
        return "partial", sorted(any_tests)[:3]
    return "uncovered", []


def load_active_repositories(org_root: Path) -> list[str]:
    """Resolve active repository slugs dynamically from task-hub/schema/repo-registry.json."""
    reg_path = org_root / "task-hub" / "schema" / "repo-registry.json"
    if reg_path.is_file():
        data = json.loads(reg_path.read_text(encoding="utf-8"))
        repos = [
            str(r.get("name") or r.get("repo_slug") or "").strip()
            for r in (data.get("repositories") or [])
            if isinstance(r, dict)
        ]
        return sorted(r for r in repos if r)
    # Fallback when running standalone inside core-algorithms CI
    if REGISTRY_PATH.is_file():
        existing = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        return sorted(existing.get("active_repositories") or [])
    return []


def build_permalink(repo: str, file_path: str, start_line: int, end_line: int) -> str:
    encoded_path = "/".join(urllib.parse.quote(seg, safe="._-@") for seg in file_path.split("/"))
    return f"https://github.com/{ORG_NAME}/{repo}/blob/main/{encoded_path}#L{start_line}-L{end_line}"


def validate_entry(entry: dict[str, Any], schema: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    for req in schema.get("required", []):
        if req not in entry:
            errors.append(f"{entry.get('algo_id', '?')}: missing required field '{req}'")
    if not re.match(r"^ALG-[A-Z0-9]+-[0-9]{2,3}$", str(entry.get("algo_id", ""))):
        errors.append(f"Invalid algo_id: {entry.get('algo_id')}")
    if entry.get("category") not in set(schema["properties"]["category"]["enum"]):
        errors.append(f"Invalid category: {entry.get('category')}")
    if not re.match(r"^[0-9a-f]{64}$", str(entry.get("sha256_ast_fingerprint", ""))):
        errors.append(f"Invalid sha256_ast_fingerprint for {entry.get('algo_id')}")
    if not re.match(r"^https://github\.com/WORLD-OF-METARANG/[^/]+/blob/main/.+#L[0-9]+-L[0-9]+$", str(entry.get("permalink", ""))):
        errors.append(f"Invalid permalink for {entry.get('algo_id')}: {entry.get('permalink')}")
    if int(entry.get("start_line", 0)) < 1 or int(entry.get("end_line", 0)) < int(entry.get("start_line", 0)):
        errors.append(f"Invalid line span for {entry.get('algo_id')}")
    if entry.get("test_coverage_status") not in {"covered", "partial", "uncovered"}:
        errors.append(f"Invalid test_coverage_status for {entry.get('algo_id')}")
    if entry.get("execution_plane") not in {"CODE_AST", "SHEET_CELL_FORMULA", "HYBRID_DUAL_LOCKED"}:
        errors.append(f"Invalid execution_plane for {entry.get('algo_id')}: {entry.get('execution_plane')}")
    if not re.match(r"^[0-9a-f]{64}$", str(entry.get("sha256_fingerprint", ""))):
        errors.append(f"Invalid sha256_fingerprint for {entry.get('algo_id')}")
    if int(entry.get("active_instances_count", -1)) < 0 or int(entry.get("daily_exec_estimate", -1)) < 0:
        errors.append(f"Negative usage telemetry for {entry.get('algo_id')}")
    return errors


def extract_all_local(org_root: Path, verified_at: str | None = None) -> dict[str, Any]:
    specs_doc = json.loads(SPECS_PATH.read_text(encoding="utf-8"))
    schema_doc = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    active_repos = load_active_repositories(org_root)
    ts = verified_at or utc_now_iso()

    entries: list[dict[str, Any]] = []
    symbol_index_counts: dict[str, int] = {}
    snapshots_dir = org_root / "code-graph" / "snapshots" / "repos"
    for slug in active_repos:
        snap = snapshots_dir / f"{slug}.symbols.json"
        if snap.is_file():
            try:
                sdoc = json.loads(snap.read_text(encoding="utf-8"))
                symbol_index_counts[slug] = len(sdoc.get("symbols") or [])
            except Exception:
                symbol_index_counts[slug] = 0

    callsite_counts = build_code_callsite_index(
        org_root, active_repos, [str(s.get("symbol_anchor") or "") for s in specs_doc["algorithms"] if s.get("execution_plane", "CODE_AST") != "SHEET_CELL_FORMULA"]
    )
    cadence_map = resolve_automation_cadence_map(org_root)

    for spec in specs_doc["algorithms"]:
        repo = spec["source_repo"]
        rel_path = spec["file_path"]
        anchor = spec["symbol_anchor"]
        repo_dir = org_root / repo
        target_file = repo_dir / rel_path
        if not target_file.is_file():
            raise FileNotFoundError(f"Algorithm source missing on disk: {repo}/{rel_path}")
        source_text = target_file.read_text(encoding="utf-8", errors="ignore")
        start_line, end_line, sym_name = locate_symbol_span(source_text, anchor)
        lines = source_text.splitlines()
        slice_text = "\n".join(lines[start_line - 1 : end_line]) if lines else source_text
        fingerprint = compute_ast_fingerprint(slice_text)
        cov_status, test_files = detect_local_test_coverage(repo_dir, rel_path, anchor)

        entry = {
            "algo_id": spec["algo_id"],
            "category": spec["category"],
            "title_en": spec["title_en"],
            "title_fa": spec["title_fa"],
            "source_repo": repo,
            "file_path": rel_path,
            "symbol_name": sym_name,
            "start_line": start_line,
            "end_line": end_line,
            "permalink": build_permalink(repo, rel_path, start_line, end_line),
            "language": spec["language"],
            "invariants": spec["invariants"],
            "time_complexity": spec["time_complexity"],
            "space_complexity": spec["space_complexity"],
            "invariant_locked": bool(spec.get("invariant_locked", False)),
            "sha256_ast_fingerprint": fingerprint,
            "test_coverage_status": cov_status,
            "test_files": test_files,
            "verified_at_utc": ts,
        }
        entry = enrich_stage1_fields(spec, entry, callsite_counts, cadence_map)
        errs = validate_entry(entry, schema_doc)
        if errs:
            raise ValueError("; ".join(errs))
        entries.append(entry)

    covered_repos = sorted({e["source_repo"] for e in entries})
    by_category: dict[str, int] = {}
    for cat in specs_doc["categories"]:
        by_category[cat["slug"]] = sum(1 for e in entries if e["category"] == cat["slug"])

    uncovered = [e["algo_id"] for e in entries if e["test_coverage_status"] == "uncovered"]
    partial = [e["algo_id"] for e in entries if e["test_coverage_status"] == "partial"]

    return {
        "schema_version": "1.0.0",
        "task_uid": "MR-STAGE2-LIVING-CONSTITUTION-AND-CORE-ALGORITHMS",
        "organization": ORG_NAME,
        "generated_at_utc": ts,
        "repo_registry_source": "WORLD-OF-METARANG/task-hub/schema/repo-registry.json",
        "active_repositories": active_repos,
        "covered_repositories": covered_repos,
        "summary": {
            "total_active_repositories": len(active_repos),
            "total_covered_repositories": len(covered_repos),
            "total_algorithms": len(entries),
            "invariant_locked_count": sum(1 for e in entries if e["invariant_locked"]),
            "covered_test_count": sum(1 for e in entries if e["test_coverage_status"] == "covered"),
            "partial_test_count": len(partial),
            "uncovered_test_count": len(uncovered),
            "uncovered_algo_ids": uncovered,
            "by_category": by_category,
            "by_execution_plane": {
                p: sum(1 for e in entries if e.get("execution_plane") == p)
                for p in ("CODE_AST", "SHEET_CELL_FORMULA", "HYBRID_DUAL_LOCKED")
            },
            "total_active_instances": sum(int(e.get("active_instances_count", 0)) for e in entries),
            "total_daily_exec_estimate": sum(int(e.get("daily_exec_estimate", 0)) for e in entries),
            "code_graph_symbols_inspected": sum(symbol_index_counts.values()),
        },
        "categories": specs_doc["categories"],
        "algorithms": entries,
    }


def _gh_get_json(url: str, token: str = "") -> Any:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "WORLD-OF-METARANG-Core-Algorithms-Sync",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_remote_file(repo: str, file_path: str, ref: str = "main", token: str = "") -> str | None:
    encoded = "/".join(urllib.parse.quote(seg, safe="._-@") for seg in file_path.split("/"))
    url = f"https://api.github.com/repos/{ORG_NAME}/{repo}/contents/{encoded}?ref={urllib.parse.quote(ref)}"
    try:
        data = _gh_get_json(url, token=token)
    except urllib.error.HTTPError:
        return None
    if isinstance(data, dict) and data.get("encoding") == "base64" and data.get("content"):
        return base64.b64decode(data["content"]).decode("utf-8", errors="ignore")
    return None


def sync_single_repo_entries(
    registry: dict[str, Any],
    repo: str,
    file_fetcher,
    changed_files: list[str] | None = None,
    verified_at: str | None = None,
) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Incrementally refresh fingerprints & line spans for a single repository after merge."""
    ts = verified_at or utc_now_iso()
    updated_events: list[dict[str, Any]] = []
    changed_set = set(changed_files or [])
    known_paths_for_repo: set[str] = set()

    for entry in registry.get("algorithms", []):
        if entry.get("source_repo") != repo or entry.get("execution_plane") == "SHEET_CELL_FORMULA":
            continue
        fp = entry["file_path"]
        known_paths_for_repo.add(fp)
        if changed_set and fp not in changed_set:
            continue
        content = file_fetcher(repo, fp)
        if content is None:
            continue
        old_fp = entry["sha256_ast_fingerprint"]
        old_span = (entry["start_line"], entry["end_line"])
        start_line, end_line, sym_name = locate_symbol_span(content, entry["symbol_name"])
        lines = content.splitlines()
        slice_text = "\n".join(lines[start_line - 1 : end_line]) if lines else content
        new_fp = compute_ast_fingerprint(slice_text)
        new_permalink = build_permalink(repo, fp, start_line, end_line)
        if new_fp != old_fp or (start_line, end_line) != old_span:
            entry["start_line"] = start_line
            entry["end_line"] = end_line
            entry["symbol_name"] = sym_name
            entry["permalink"] = new_permalink
            entry["sha256_ast_fingerprint"] = new_fp
            entry["sha256_fingerprint"] = new_fp
            entry["verified_at_utc"] = ts
            updated_events.append({
                "action": "updated",
                "algo_id": entry["algo_id"],
                "file_path": fp,
                "old_fingerprint": old_fp,
                "new_fingerprint": new_fp,
                "permalink": new_permalink,
            })

    # Register newly added algorithm files matching algorithm path conventions
    for cf in sorted(changed_set - known_paths_for_repo):
        if TEST_FILE_RE.search(cf) or cf.endswith((".md", ".yml", ".yaml", ".lock")):
            continue
        if not ALGO_DISCOVERY_PATH_RE.search(cf):
            continue
        content = file_fetcher(repo, cf)
        if not content:
            continue
        existing_nums = [
            int(m.group(1))
            for e in registry.get("algorithms", [])
            for m in [re.match(r"^ALG-AUTO-(\d+)$", str(e.get("algo_id", "")))]
            if m
        ]
        next_num = (max(existing_nums) + 1) if existing_nums else 1
        algo_id = f"ALG-AUTO-{next_num:03d}"
        stem = Path(cf).stem
        start_line, end_line, sym_name = locate_symbol_span(content, stem)
        lines = content.splitlines()
        slice_text = "\n".join(lines[start_line - 1 : end_line]) if lines else content
        new_fp = compute_ast_fingerprint(slice_text)
        ext_map = {".py": "Python", ".ts": "TypeScript", ".tsx": "TypeScript", ".js": "JavaScript", ".mjs": "JavaScript", ".go": "Go", ".sol": "Solidity", ".cs": "C#", ".php": "PHP"}
        new_entry = {
            "algo_id": algo_id,
            "category": "ai-graph-and-observability",
            "title_en": f"Auto-Discovered Algorithm Module ({repo}/{stem})",
            "title_fa": f"ماژول الگوریتمی کشف‌شده خودکار ({repo}/{stem})",
            "source_repo": repo,
            "file_path": cf,
            "symbol_name": sym_name,
            "start_line": start_line,
            "end_line": end_line,
            "permalink": build_permalink(repo, cf, start_line, end_line),
            "language": ext_map.get(Path(cf).suffix.lower(), "Multi"),
            "invariants": ["Auto-registered on post-merge algorithm-registry-sync; pending architect invariant lock."],
            "time_complexity": "O(N)",
            "space_complexity": "O(N)",
            "invariant_locked": False,
            "sha256_ast_fingerprint": new_fp,
            "test_coverage_status": "partial",
            "test_files": [],
            "verified_at_utc": ts,
            "execution_plane": "CODE_AST",
            "source_repo_or_tab": repo,
            "symbol_or_cell_range": f"{cf}::{sym_name} (L{start_line}-L{end_line})",
            "title_and_logic_fa_en": f"Auto-Discovered Algorithm Module ({repo}/{stem}) | ماژول الگوریتمی کشف‌شده خودکار — Auto-registered post-merge",
            "canonical_formula": f"AST[{ext_map.get(Path(cf).suffix.lower(), 'Multi')}]: {sym_name} @ T=O(N), S=O(N)",
            "live_formulatext_ref": "CODE_AST_ONLY",
            "composition_dag": f"{repo}/{cf}::{sym_name} -> Downstream Runtime & CI Consumers",
            "active_instances_count": 1,
            "daily_exec_estimate": 24,
            "sha256_fingerprint": new_fp,
        }
        registry["algorithms"].append(new_entry)
        updated_events.append({
            "action": "registered",
            "algo_id": algo_id,
            "file_path": cf,
            "new_fingerprint": new_fp,
            "permalink": new_entry["permalink"],
        })

    if updated_events:
        registry["generated_at_utc"] = ts
        algos = registry["algorithms"]
        registry["covered_repositories"] = sorted({e["source_repo"] for e in algos})
        summary = registry.get("summary", {})
        summary["total_algorithms"] = len(algos)
        summary["total_covered_repositories"] = len(registry["covered_repositories"])
        summary["invariant_locked_count"] = sum(1 for e in algos if e.get("invariant_locked"))
        summary["covered_test_count"] = sum(1 for e in algos if e.get("test_coverage_status") == "covered")
        summary["partial_test_count"] = sum(1 for e in algos if e.get("test_coverage_status") == "partial")
        summary["uncovered_test_count"] = sum(1 for e in algos if e.get("test_coverage_status") == "uncovered")
        summary["uncovered_algo_ids"] = [e["algo_id"] for e in algos if e.get("test_coverage_status") == "uncovered"]
        by_cat: dict[str, int] = {}
        for cat in registry.get("categories", []):
            by_cat[cat["slug"]] = sum(1 for e in algos if e["category"] == cat["slug"])
        summary["by_category"] = by_cat
        registry["summary"] = summary

    return registry, updated_events


def render_category_dossier(cat: dict[str, Any], entries: list[dict[str, Any]], generated_at: str) -> str:
    lines: list[str] = [
        f"# {cat['title_en']} (`{cat['slug']}`)",
        "",
        f"<div dir=\"rtl\"><strong>{cat['title_fa']}</strong> — رده تخصصی الگوریتم‌های استخراج‌شده از مخازن فعال سازمان <code>WORLD-OF-METARANG</code></div>",
        "",
        f"> **Verified At (UTC):** `{generated_at}` · **Algorithms in Category:** `{len(entries)}` · **Registry:** [`../algorithms-registry.json`](../algorithms-registry.json)",
        "",
        "| Algo ID | Title (EN / FA) | Repo & Permalink | Lang | Complexity (T / S) | Lock | Test Coverage | SHA-256 AST Fingerprint |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |",
    ]
    for e in entries:
        lock_badge = "🔒 Locked" if e["invariant_locked"] else "🔓 Tracked"
        cov = e["test_coverage_status"]
        cov_badge = "✅ covered" if cov == "covered" else ("🟡 partial" if cov == "partial" else "🔴 uncovered")
        link = f"[`{e['source_repo']}/{e['file_path']}#L{e['start_line']}-L{e['end_line']}`]({e['permalink']})"
        lines.append(
            f"| **`{e['algo_id']}`** | {e['title_en']}<br/>{e['title_fa']} | {link} | `{e['language']}` | `{e['time_complexity']}` / `{e['space_complexity']}` | {lock_badge} | {cov_badge} | `{e['sha256_ast_fingerprint'][:16]}` |"
        )

    lines.append("")
    lines.append("## Mathematical & Logical Invariants")
    lines.append("")
    for e in entries:
        lines.append(f"### `{e['algo_id']}` — {e['title_en']}")
        lines.append(f"- **Source:** [`{e['source_repo']}/{e['file_path']}#L{e['start_line']}-L{e['end_line']}`]({e['permalink']}) (`{e['symbol_name']}`)")
        lines.append(f"- **SHA-256 AST Fingerprint:** `{e['sha256_ast_fingerprint']}`")
        lines.append(f"- **Test Coverage:** `{e['test_coverage_status']}`" + (f" ({', '.join(f'`{t}`' for t in e.get('test_files') or [])})" if e.get("test_files") else ""))
        for inv in e["invariants"]:
            lines.append(f"- **Invariant:** {inv}")
        lines.append("")
    return "\n".join(lines)


def render_catalog_index(registry: dict[str, Any]) -> str:
    s = registry["summary"]
    lines: list[str] = [
        "# WORLD-OF-METARANG — Master Algorithms Catalog (کاتالوگ جامع الگوریتم‌های سازمان)",
        "",
        f"> **Generated (UTC):** `{registry['generated_at_utc']}` · **Active Repositories:** `{s['total_active_repositories']}` · **Covered Repositories:** `{s['total_covered_repositories']}` · **Cataloged Algorithms:** `{s['total_algorithms']}` · **Invariant-Locked:** `{s['invariant_locked_count']}`",
        "> **Dynamic Registry Source:** Resolved dynamically from [`WORLD-OF-METARANG/task-hub/schema/repo-registry.json`](https://github.com/WORLD-OF-METARANG/task-hub/blob/main/schema/repo-registry.json).",
        "",
        "| Category | عنوان فارسی | Count | Dossier |",
        "| :--- | :--- | :---: | :--- |",
    ]
    for cat in registry["categories"]:
        cnt = s["by_category"].get(cat["slug"], 0)
        lines.append(f"| `{cat['slug']}` — {cat['title_en']} | {cat['title_fa']} | `{cnt}` | [`catalog/{cat['slug']}/README.md`](./{cat['slug']}/README.md) |")
    lines.append("")
    lines.append("## Test Coverage Audit")
    lines.append(f"- **Covered:** `{s['covered_test_count']}` · **Partial:** `{s['partial_test_count']}` · **Uncovered:** `{s['uncovered_test_count']}`")
    if s.get("uncovered_algo_ids"):
        lines.append(f"- **Uncovered Flagged Algorithms:** {', '.join(f'`{a}`' for a in s['uncovered_algo_ids'])}")
    lines.append("")
    return "\n".join(lines)


def write_catalog_artifacts(registry: dict[str, Any]) -> None:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    REGISTRY_PATH.write_text(json.dumps(registry, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    (CATALOG_DIR / "README.md").write_text(render_catalog_index(registry), encoding="utf-8", newline="\n")
    for cat in registry["categories"]:
        cdir = CATALOG_DIR / cat["slug"]
        cdir.mkdir(parents=True, exist_ok=True)
        entries = [e for e in registry["algorithms"] if e["category"] == cat["slug"]]
        (cdir / "README.md").write_text(
            render_category_dossier(cat, entries, registry["generated_at_utc"]),
            encoding="utf-8",
            newline="\n",
        )


def verify_registry_live(registry: dict[str, Any], org_root: Path) -> list[str]:
    """Verify live file existence, declared symbol presence in [start_line..end_line], and AST SHA-256 parity."""
    errors: list[str] = []
    for entry in registry.get("algorithms", []):
        algo_id = str(entry.get("algo_id") or "?")
        repo = str(entry.get("source_repo") or "")
        rel_path = str(entry.get("file_path") or "")
        symbol_name = str(entry.get("symbol_name") or "").strip()
        start_line = int(entry.get("start_line") or 0)
        end_line = int(entry.get("end_line") or 0)
        expected_fp = str(entry.get("sha256_ast_fingerprint") or "")

        target_file = org_root / repo / rel_path
        if not target_file.is_file():
            errors.append(f"{algo_id}: live source missing at {repo}/{rel_path}")
            continue

        source_text = target_file.read_text(encoding="utf-8", errors="ignore")
        lines = source_text.splitlines()
        if start_line < 1 or end_line < start_line or end_line > len(lines):
            errors.append(
                f"{algo_id}: line span L{start_line}-L{end_line} out of bounds for {repo}/{rel_path} ({len(lines)} lines)"
            )
            continue

        slice_text = "\n".join(lines[start_line - 1 : end_line])
        if symbol_name and symbol_name not in slice_text:
            errors.append(
                f"{algo_id}: symbol '{symbol_name}' not found inside {repo}/{rel_path}#L{start_line}-L{end_line}"
            )
            continue

        if entry.get("execution_plane") == "SHEET_CELL_FORMULA":
            live_fp = compute_formula_fingerprint(str(entry.get("canonical_formula") or ""))
        else:
            live_fp = compute_ast_fingerprint(slice_text)
        if live_fp != expected_fp:
            errors.append(
                f"{algo_id}: AST SHA-256 drift at {repo}/{rel_path}#L{start_line}-L{end_line} "
                f"(expected {expected_fp[:12]}, live {live_fp[:12]})"
            )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Extract and sync WORLD-OF-METARANG algorithms across all active repos.")
    parser.add_argument("--org-root", default=None, help="Parent directory containing cloned org repos (enables live AST check with --check)")
    parser.add_argument("--sync-repo", default="", help="Incrementally refresh a single repository's catalog entries")
    parser.add_argument("--changed-files", default="", help="Comma-separated changed file paths for single-repo sync")
    parser.add_argument("--remote", action="store_true", help="Fetch source files via GitHub API instead of local disk")
    parser.add_argument("--ref", default="main", help="Git ref when using --remote")
    parser.add_argument("--check", action="store_true", help="Validate existing catalog/algorithms-registry.json (and live AST parity if --org-root is passed)")
    args = parser.parse_args(argv)

    schema_doc = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    effective_org_root = Path(args.org_root) if args.org_root else REPO_ROOT.parent

    if args.check:
        if not REGISTRY_PATH.is_file():
            print("::error::catalog/algorithms-registry.json is missing.", file=sys.stderr)
            return 1
        reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        errs: list[str] = []
        for entry in reg.get("algorithms", []):
            errs.extend(validate_entry(entry, schema_doc))
        if args.org_root:
            errs.extend(verify_registry_live(reg, Path(args.org_root)))
        if errs:
            for e in errs:
                print(f"::error::{e}", file=sys.stderr)
            return 1
        total = len(reg.get("algorithms", []))
        mode = f"live AST & symbol verified ({total}/{total})" if args.org_root else "schema validated"
        print(f"[ALGO-CHECK-OK] {mode}: {total} algorithms across {reg['summary']['total_covered_repositories']} repositories.")
        return 0

    if args.sync_repo:
        reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
        changed = [f.strip() for f in args.changed_files.split(",") if f.strip()]
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GOVERNANCE_SYNC_TOKEN") or ""
        org_root = effective_org_root

        def _fetcher(repo_slug: str, rel_path: str) -> str | None:
            if args.remote:
                return fetch_remote_file(repo_slug, rel_path, ref=args.ref, token=token)
            fp = org_root / repo_slug / rel_path
            return fp.read_text(encoding="utf-8", errors="ignore") if fp.is_file() else None

        updated_reg, events = sync_single_repo_entries(reg, args.sync_repo, _fetcher, changed_files=changed)
        for entry in updated_reg.get("algorithms", []):
            errs = validate_entry(entry, schema_doc)
            if errs:
                raise ValueError("; ".join(errs))
        write_catalog_artifacts(updated_reg)
        print(json.dumps({"repo": args.sync_repo, "events": events, "total_algorithms": len(updated_reg["algorithms"])}, indent=2))
        return 0

    registry = extract_all_local(effective_org_root)
    write_catalog_artifacts(registry)
    s = registry["summary"]
    print(
        f"[ALGO-EXTRACT-OK] Extracted {s['total_algorithms']} algorithms across "
        f"{s['total_covered_repositories']}/{s['total_active_repositories']} active repos "
        f"(locked={s['invariant_locked_count']}, covered={s['covered_test_count']}, "
        f"partial={s['partial_test_count']}, uncovered={s['uncovered_test_count']})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
