#!/usr/bin/env python3
"""Validate frozen lesson/source proof; optionally replay mutable local labs.

Default: read-only stdlib checks, no SDK/provider invocation, no workbench import.
--run-workbench: one finite replay of 54 local commands, never polling. Its
results describe those current bytes, not a final-code or native-service signoff.
--run-example-22: execute the exact frozen stdlib-only six-case content example.
"""
from __future__ import annotations

import argparse
import copy
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys


class EvidenceError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise EvidenceError(message)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def load(path):
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def digest(value):
    data = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(data.encode()).hexdigest()


def file_digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)


def citations(value):
    text = "\n".join(strings(value))
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"`[^`]*`", "", text)
    return list(dict.fromkeys(re.findall(r"\[((?:source-\d+|pedagogy-\d+|\d+))\]", text)))


def section_records(lesson, canonical_url_ids):
    chunks = re.split(r"(?=^## Chunk)", lesson["theory_markdown"], flags=re.M)[1:]
    declared = {s["id"]: s for s in lesson["sources"]}
    result = []
    for number, chunk in enumerate(chunks, 1):
        heading = chunk.splitlines()[0].removeprefix("## ")
        body = re.sub(r"^##[^\n]*\n", "", chunk).strip()
        refs = []
        for ref in citations(chunk):
            require(ref in declared, f"Undeclared citation {lesson['id']} {ref}")
            refs.append({"authored_id": ref, "manifest_id": canonical_url_ids[declared[ref]["url"]]})
        result.append({
            "lesson_id": lesson["id"], "path": f"lessons/{lesson['id']}/lesson.json",
            "field": "theory_markdown", "section": heading, "chunk_number": number,
            "section_words": len(chunk.split()),
            "section_sha256": hashlib.sha256(chunk.encode()).hexdigest(),
            "actual_excerpt": " ".join(body.split()[:63]), "inline_source_refs": refs,
        })
    return result


def content_proof(lesson, canonical_url_ids):
    declared = {s["id"]: s for s in lesson["sources"]}
    require(len(declared) == len(lesson["sources"]), f"Duplicate lesson sources {lesson['id']}")
    fields = {}
    for field, value in lesson.items():
        if field == "sources":
            continue
        refs = citations(value)
        require(set(refs) <= set(declared), f"Undeclared inline reference {lesson['id']}/{field}")
        if refs:
            fields[field] = refs
    resolved = []
    for source in lesson["sources"]:
        require(source["url"] in canonical_url_ids, f"Unregistered lesson URL {source['url']}")
        resolved.append({"authored_id": source["id"], "manifest_id": canonical_url_ids[source["url"]],
                         "url": source["url"], "title": source["title"]})
    return {
        "id": lesson["id"], "title": lesson["title"], "module": lesson["module"],
        "sources": lesson["sources"], "canonical_sources": resolved,
        "inline_refs_by_field": fields,
        "theory_sections": section_records(lesson, canonical_url_ids),
        "worked_example_sha256": hashlib.sha256(lesson["worked_example"].encode()).hexdigest(),
        "exercise_sha256": [digest(e) for e in lesson["exercises"]],
        "quiz_sha256": {q["id"]: digest(q) for q in lesson["quiz"]},
        "quiz_keys": {q["id"]: q["correct"] for q in lesson["quiz"]},
    }


def value_at(value, path):
    for part in path.split("."):
        value = value[int(part)] if isinstance(value, list) else value[part]
    return value


def validate(root, record):
    require(record["schema_version"] == 2, "Expected evidence schema 2")
    manifest = load(root / "research/source-manifest.json")
    blueprint = load(root / "research/blueprint.json")
    expected_tasks = {t["local_id"] for d in blueprint["domains"] for t in d["tasks"]}
    source_map = {str(s["id"]): s for s in manifest["sources"]}
    urls = {s["url"]: str(s["id"]) for s in manifest["sources"]}
    require(set(record["source_ledger"]) == set(source_map), "Source ledger omitted/added canonical IDs")
    require(record["source_ledger"] == source_map, "Source ledger fields differ from current manifest")
    lesson_paths = sorted((root / "lessons").glob("*/lesson.json"))
    lessons = {p.parent.name: load(p) for p in lesson_paths}
    expected_lessons = {f"{i:02d}" for i in range(1, 28)}
    require(set(lessons) == expected_lessons, "Expected exactly lessons 01–27")
    require(set(record["frozen_lesson_sha256"]) == {f"lessons/{i}/lesson.json" for i in expected_lessons},
            "Frozen lesson hash map omitted/added a lesson")
    require(set(record["lesson_proofs"]) == expected_lessons, "Lesson proof omitted/added an ID")
    authority_files = {"COURSE-CONTRACT.md", "CONTENT-SCHEMA.md", "research/blueprint.json",
                       "research/source-manifest.json"}
    require(set(record["authority_snapshot_sha256"]) == authority_files, "Authority pins omitted a required file")
    pins = dict(record["frozen_lesson_sha256"], **record["authority_snapshot_sha256"])
    require(record["input_file_sha256"] == pins, "Mixed or omitted immutable pins")
    require(not any(p.startswith(("workbench/", "examples/", "data/")) for p in pins),
            "Mutable runtime code must not be frozen as final content")
    for relative, wanted in pins.items():
        require(file_digest(root / relative) == wanted, f"Stale frozen/authority input: {relative}")
    alias_map = []
    exercises = quiz_count = 0
    for ident, lesson in lessons.items():
        require(lesson["id"] == ident, f"Lesson identifier mismatch: {ident}")
        proof = content_proof(lesson, urls)
        require(proof == record["lesson_proofs"][ident], f"Stale theory/assessment/source proof: {ident}")
        require(len(proof["theory_sections"]) == 3, f"Missing theory chunk: {ident}")
        require(len(lesson["exercises"]) == 3 and len(lesson["quiz"]) == 4, f"Missing assessment: {ident}")
        require(len({q["id"] for q in lesson["quiz"]}) == 4, f"Duplicate quiz ID: {ident}")
        for exercise in lesson["exercises"]:
            require(len(exercise["hints"]) == 3 and exercise["solution"] and exercise["explanation"],
                    f"Incomplete exercise: {ident}")
        for q in lesson["quiz"]:
            require(len(q["options"]) == 4 and len(q["distractor_explanations"]) == 4,
                    f"Options/explanations not aligned: {ident}/{q['id']}")
            require(q["correct"] and len(set(q["correct"])) == len(q["correct"]), f"Bad key: {ident}/{q['id']}")
            require(all(type(i) is int and 0 <= i < 4 for i in q["correct"]), f"Bad key index: {ident}/{q['id']}")
            require(all((not e) if i in q["correct"] else bool(e)
                        for i, e in enumerate(q["distractor_explanations"])), f"Bad feedback alignment: {ident}/{q['id']}")
        for source in proof["canonical_sources"]:
            nominal = source["authored_id"].removeprefix("source-")
            if nominal != source["manifest_id"]:
                alias_map.append({"lesson_id": ident, "authored_id": source["authored_id"],
                                  "manifest_id": source["manifest_id"], "url": source["url"],
                                  "resolution": "Exact URL match; lesson left unchanged."})
        exercises += len(lesson["exercises"])
        quiz_count += len(lesson["quiz"])
    require(alias_map == record["source_crosscheck"]["authored_aliases_resolved_by_exact_url"], "Stale alias map")
    rows = record["rows"]
    require(len(rows) == 24 and {r["task_id"] for r in rows} == expected_tasks, "Task rows missing or duplicated")
    refs, unique_exercises, unique_quizzes = set(), set(), set()
    for row in rows:
        tid = row["task_id"]
        require(row["scope_taught"] and not row["full_task_runtime_verified"], f"Overstated task: {tid}")
        require(row["theory"] and row["executed_practice"] and row["sources"], f"Empty evidence: {tid}")
        for anchor in row["theory"]:
            expected = record["lesson_proofs"][anchor["lesson_id"]]["theory_sections"][anchor["chunk_number"] - 1]
            require(anchor == expected, f"Stale exact theory anchor: {tid}")
            refs.update(r["manifest_id"] for r in anchor["inline_source_refs"])
        e = row["independent_exercise"]
        actual_e = lessons[e["lesson_id"]]["exercises"][e["one_based_number"] - 1]
        require(actual_e == e["exact_authored_object"] and digest(actual_e) == e["content_sha256"], f"Stale full exercise: {tid}")
        require(actual_e["prompt"] == e["prompt"], f"Stale exercise prompt: {tid}")
        unique_exercises.add((e["lesson_id"], e["one_based_number"]))
        q = row["quiz"]
        actual_q = next(x for x in lessons[q["lesson_id"]]["quiz"] if x["id"] == q["id"])
        require(actual_q == q["exact_authored_object"] and digest(actual_q) == q["content_sha256"], f"Stale full quiz: {tid}")
        require(actual_q["correct"] == q["correct_zero_based"] and actual_q["stem"] == q["stem"], f"Stale key/stem: {tid}")
        unique_quizzes.add((q["lesson_id"], q["id"]))
        row_sources = {s["id"]: s for s in row["sources"]}
        row_refs = {r["manifest_id"] for a in row["theory"] for r in a["inline_source_refs"]}
        for ident, authored in ((e["lesson_id"], actual_e), (q["lesson_id"], actual_q)):
            declared = {s["id"]: s for s in lessons[ident]["sources"]}
            row_refs.update(urls[declared[ref]["url"]] for ref in citations(authored))
        require(row_refs <= set(row_sources), f"Row sources omit actual theory/assessment references: {tid}")
        for sid, source in row_sources.items():
            require(sid in source_map, f"Unknown row source: {tid}/{sid}")
            for field in ("url", "title", "accessed_date"):
                require(source[field] == source_map[sid][field], f"Stale source field {tid}/{sid}/{field}")
            require(source["manifest_entry_sha256"] == digest(source_map[sid]), f"Stale source metadata {tid}/{sid}")
        for pair in row["executed_practice"]:
            for variant in ("baseline", "perturbed"):
                w = record["lab_evidence"][pair["lesson_id"]][variant]
                stored = pair[variant]
                require(stored["command"] == w["command"] and stored["observed_decision"] == w["decision"], f"Stale witness: {tid}")
                require(stored["observed_assertions"] == [a for a in w["assertions"] if not a["path"].startswith("safety.")],
                        f"Omitted/changed row assertions: {tid}")
    require(len(unique_exercises) == len(unique_quizzes) == 24, "Independent assessment slots omitted/reused")
    require(set(record["lab_evidence"]) == expected_lessons, "Lab evidence omitted a lesson")
    count = 0
    for ident, variants in record["lab_evidence"].items():
        require(set(variants) == {"baseline", "perturbed"}, f"Lab variants missing: {ident}")
        for variant, witness in variants.items():
            require(witness["assertions"] and witness["exit_code"] == 0, f"No executed assertions: {ident}/{variant}")
            for check in witness["assertions"]:
                require(check["passed"] is True and type(check["expected"]) is type(check["observed"])
                        and check["expected"] == check["observed"], f"Invalid recorded assertion: {ident}/{variant}")
                count += 1
    require(count == record["summary"]["lab_assertions_passed"] == 304, "Historical assertion count mismatch")
    direct = record["direct_source_evidence"]
    require(set(direct) == {"legacy-mcp-lifecycle", "legacy-mcp-transports"}, "Legacy direct evidence omitted")
    for sid, source in direct.items():
        require(source["central_manifest_id"] is None and source["verification_mode"] == "documentation retrieval only",
                f"Direct source mislabeled as central/native: {sid}")
        require(source["url"].startswith("https://modelcontextprotocol.io/specification/2025-11-25/"), f"Unexpected official legacy URL: {sid}")
        require(digest(source["verbatim_excerpts"]) == source["excerpt_sha256"], f"Direct excerpt hash mismatch: {sid}")
    mcp_row = next(r for r in rows if r["task_id"] == "D8.2")
    require(set(mcp_row["direct_source_ids"]) == set(direct), "MCP row omits direct legacy sources")
    require(record["runtime_status"]["final_code_signoff"] is False, "Mutable code falsely frozen as final")
    require(record["worked_example_22"]["expected"] == {"tp": 2, "fp": 1, "fn": 2, "tn": 1,
            "precision": "2/3", "recall": "1/2", "agreement": "1/2", "positive_count": 4}, "Wrong corrected six-case metrics")
    require(record["worked_example_22"]["observed"] == record["worked_example_22"]["expected"], "Example result mismatch")
    require(record["worked_example_22"]["worked_example_sha256"] == hashlib.sha256(lessons["22"]["worked_example"].encode()).hexdigest(),
            "Example22 observation is not bound to the current authored block")
    corrections = record["targeted_content_corrections"]
    require(corrections["lesson01_exercise3"]["exact_authored_object"] == lessons["01"]["exercises"][2],
            "Stale corrected lesson01 routing solution")
    corrected_ids = {(q["lesson_id"], q["id"]) for q in corrections["questions"]}
    require(corrected_ids == {("04", "q2"), ("07", "q1"), ("14", "q2"), ("22", "q16"),
                              ("25", "q25"), ("25", "q26"), ("27", "q33"), ("27", "q35")},
            "Targeted corrected assessments omitted or added")
    for q in corrections["questions"]:
        actual = next(item for item in lessons[q["lesson_id"]]["quiz"] if item["id"] == q["id"])
        require(q["exact_authored_object"] == actual, f"Stale corrected question options/key/feedback: {q['id']}")
    require(record["summary"]["task_rows"] == record["summary"]["scope_taught_rows"] == 24
            and record["summary"]["missing_task_rows"] == [], "Summary omitted task scope")
    return {"task_rows": len(rows), "lessons": len(lessons), "exercises": exercises, "quiz_items": quiz_count,
            "historical_lab_assertions": count, "live_verified": False, "runtime_code_frozen": False}


def run_example_22(root, record):
    lesson = load(root / "lessons/22/lesson.json")
    blocks = re.findall(r"```python\n(.*?)```", lesson["worked_example"], flags=re.S)
    require(len(blocks) == 1, "Expected one exact lesson22 Python block")
    probe = '\nimport json\nprint(json.dumps({"tp":tp,"fp":fp,"fn":fn,"tn":tn,"precision":str(precision),"recall":str(recall),"agreement":str(agreement),"positive_count":sum(human)},sort_keys=True))\n'
    proc = subprocess.run([sys.executable, "-I", "-B", "-c", blocks[0] + probe], cwd=root,
                          capture_output=True, text=True, timeout=10)
    require(proc.returncode == 0, f"Lesson22 example failed: {proc.stderr[-1000:]}")
    observed = json.loads(proc.stdout)
    require(observed == record["worked_example_22"]["expected"], f"Lesson22 metrics differ: {observed}")
    return observed


def run_workbench(root, record):
    # Explicit finite replay: never imports SDKs, uses --live, or polls for readiness.
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONPATH=str(root / "src"))
    before = {str(p.relative_to(root)): file_digest(p) for base in ("workbench", "examples", "data")
              for p in (root / base).rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}
    count = runs = 0
    for ident, variants in record["lab_evidence"].items():
        for variant, witness in variants.items():
            command = [sys.executable, "-B", "-m", "workbench", "lab", ident, "--variant", variant]
            proc = subprocess.run(command, cwd=root, env=env, capture_output=True, text=True, timeout=30)
            require(proc.returncode == 0, f"Current lab failed: {ident}/{variant}: {proc.stderr[-1000:]}")
            value = json.loads(proc.stdout)
            require(value["decision"] == witness["decision"], f"Changed decision: {ident}/{variant}")
            for check in witness["assertions"]:
                observed = value_at(value, check["path"])
                require(type(observed) is type(check["expected"]) and observed == check["expected"],
                        f"Changed current assertion: {ident}/{variant}/{check['path']}: {observed!r}")
                count += 1
            runs += 1
    after = {str(p.relative_to(root)): file_digest(p) for base in ("workbench", "examples", "data")
             for p in (root / base).rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc"}
    require(before == after, "Runtime sources changed during the single replay; no stable-current-run claim")
    return {"commands": runs, "assertions": count, "current_runtime_tree_digest": digest(after),
            "final_code_signoff": False, "scope": "current local algorithms only; native/live unverified"}


def negative_self_tests(root, record):
    def missing_source(r):
        r["source_ledger"].pop(next(iter(r["source_ledger"])))
    def missing_lesson(r):
        r["lesson_proofs"].pop("22")
    def altered_key(r):
        r["rows"][0]["quiz"]["correct_zero_based"] = [7]
    def omitted_inline(r):
        r["lesson_proofs"]["22"]["inline_refs_by_field"].clear()
    def altered_source(r):
        r["rows"][0]["sources"][0]["url"] += "?incorrect"
    def omitted_task(r):
        r["rows"].pop()
    def omitted_assertion(r):
        r["rows"][0]["executed_practice"][0]["baseline"]["observed_assertions"].clear()
    mutations = [missing_source, missing_lesson, altered_key, omitted_inline, altered_source, omitted_task, omitted_assertion]
    for mutate in mutations:
        altered = copy.deepcopy(record)
        mutate(altered)
        try:
            validate(root, altered)
        except EvidenceError:
            continue
        raise EvidenceError(f"Validator accepted mutation: {mutate.__name__}")
    return len(mutations)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--record", type=Path)
    parser.add_argument("--run-example-22", action="store_true")
    parser.add_argument("--run-workbench", action="store_true")
    parser.add_argument("--self-test", action="store_true", help="Reject seven in-memory record corruptions; no file writes")
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        record = load(args.record or root / "release/skill-evidence.json")
        result = validate(root, record)
        result["status"] = "PASS_FROZEN_CONTENT"
        result["checked_at_utc"] = dt.datetime.now(dt.timezone.utc).isoformat()
        if args.run_example_22:
            result["worked_example_22"] = run_example_22(root, record)
        if args.self_test:
            result["negative_validator_tests"] = negative_self_tests(root, record)
        if args.run_workbench:
            result["current_workbench_replay"] = run_workbench(root, record)
        print(json.dumps(result, sort_keys=True))
        return 0
    except (EvidenceError, OSError, ValueError, KeyError, IndexError, StopIteration, subprocess.TimeoutExpired) as exc:
        print(json.dumps({"status": "FAIL", "reason": str(exc), "native_live_verified": False}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
