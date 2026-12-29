#!/usr/bin/env python3
"""RFC-3986 Permalink Canonicalizer & Non-Mutating Registry Coverage Refresher (BUG-CA-REGISTRY-FRESHNESS-COV-01)."""
from __future__ import annotations
import copy
import hashlib
import pathlib
import re
import urllib.parse
from typing import Any

PERMALINK_RE = re.compile(
    "^https://github[.]com/(?P<org>[^/]+)/(?P<repo>[^/]+)/blob/main/(?P<path>[^# ]+)#L(?P<s_line>[0-9]+)-L(?P<e_line>[0-9]+)$"
)


def canonicalize_rfc3986_permalink(org: str, repo: str, file_path: str, start_line: int, end_line: int) -> str:
    """Normalize repo path segments to single-pass RFC-3986 %20 encoding without double-encoding."""
    if start_line < 1 or end_line < start_line:
        raise ValueError(f"Invalid line span: {start_line}..{end_line}")
    clean_segments: list[str] = []
    for raw_seg in file_path.strip("/").split("/"):
        unquoted = urllib.parse.unquote(raw_seg)
        if not unquoted or unquoted in (".", ".."):
            raise ValueError(f"Unsafe path segment in {file_path!r}")
        clean_segments.append(urllib.parse.quote(unquoted, safe="._-@"))
    encoded_path = "/".join(clean_segments)
    return f"https://github.com/{org}/{repo}/blob/main/{encoded_path}#L{start_line}-L{end_line}"


def validate_permalink_parity(entry: dict[str, Any], org: str = "WORLD-OF-METARANG") -> list[str]:
    perm = str(entry.get("permalink") or "")
    m = PERMALINK_RE.match(perm)
    if not m:
        return [f"{entry.get('algo_id')}: malformed RFC-3986 permalink {perm!r}"]
    if "%2520" in perm or " " in perm:
        return [f"{entry.get('algo_id')}: uncanonical whitespace or double-encoded %2520 in {perm!r}"]
    expected = canonicalize_rfc3986_permalink(
        org, str(entry["source_repo"]), str(entry["file_path"]), int(entry["start_line"]), int(entry["end_line"])
    )
    decoded = "/".join(urllib.parse.unquote(s) for s in m.group("path").split("/"))
    errs: list[str] = []
    if perm != expected:
        errs.append(f"{entry.get('algo_id')}: permalink drift (expected {expected}, got {perm})")
    if decoded != str(entry["file_path"]).strip("/"):
        errs.append(f"{entry.get('algo_id')}: decoded path {decoded!r} != {entry['file_path']!r}")
    return errs


def discover_cross_repo_verification_tests(tests_dir: pathlib.Path) -> dict[str, list[str]]:
    mapping: dict[str, list[str]] = {}
    for tf in sorted(tests_dir.glob("test_*.py")):
        rel = f"core-algorithms/tests/{tf.name}"
        text = tf.read_text(encoding="utf-8")
        for aid in set(re.findall("ALG-[A-Z0-9]+-[0-9]{2,3}", text)):
            mapping.setdefault(aid, []).append(rel)
    return mapping


def refresh_registry_metadata_preserving_ast(
    registry: dict[str, Any], tests_dir: pathlib.Path, verified_at_utc: str
) -> dict[str, Any]:
    """Refresh timestamps, RFC-3986 permalinks, and test coverage while preserving all 65 AST hashes."""
    updated = copy.deepcopy(registry)
    local_verifiers = discover_cross_repo_verification_tests(tests_dir)
    org = str(updated.get("organization") or "WORLD-OF-METARANG")

    for entry in updated.get("algorithms", []):
        aid = entry["algo_id"]
        entry["permalink"] = canonicalize_rfc3986_permalink(
            org, entry["source_repo"], entry["file_path"], int(entry["start_line"]), int(entry["end_line"])
        )
        errs = validate_permalink_parity(entry, org=org)
        if errs:
            raise ValueError("; ".join(errs))
        extra_tests = local_verifiers.get(aid, [])
        merged_tests = list(dict.fromkeys([*(entry.get("test_files") or []), *extra_tests]))
        if extra_tests or entry.get("test_coverage_status") == "covered":
            entry["test_coverage_status"] = "covered"
        entry["test_files"] = merged_tests[:5]
        entry["verified_at_utc"] = verified_at_utc

    algos = updated["algorithms"]
    updated["generated_at_utc"] = verified_at_utc
    summary = updated["summary"]
    summary["covered_test_count"] = sum(1 for e in algos if e["test_coverage_status"] == "covered")
    summary["partial_test_count"] = sum(1 for e in algos if e["test_coverage_status"] == "partial")
    summary["uncovered_test_count"] = sum(1 for e in algos if e["test_coverage_status"] == "uncovered")
    summary["uncovered_algo_ids"] = [e["algo_id"] for e in algos if e["test_coverage_status"] == "uncovered"]
    return updated


def linear_vesting_releasable(total: int, start: int, cliff: int, duration: int, now: int, claimed: int) -> int:
    """ALG-TOK-03 deterministic reference model."""
    if duration <= 0 or total <= 0 or now < start + cliff:
        return 0
    vested = total if now >= start + duration else (total * (now - start)) // duration
    return max(0, vested - max(0, claimed))


def deterministic_edge_digest(source_repo: str, target_repo: str, relation: str) -> str:
    """ALG-AI-08 / ALG-MFL-07 / ALG-MFL-09 / ALG-TOK-10 deterministic SHA-256 contract digest."""
    return hashlib.sha256(f"{source_repo}->{target_repo}:{relation}".encode("utf-8")).hexdigest()
