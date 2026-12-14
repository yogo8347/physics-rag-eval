"""The question set stays well formed (offline, no corpus needed)."""
import json
from pathlib import Path


def test_question_file_is_well_formed():
    rows = [json.loads(line) for line in (Path(__file__).resolve().parents[1] / "questions.jsonl").read_text(encoding="utf-8").splitlines() if line.strip()]
    answerable = [r for r in rows if r.get("answerable", True)]
    unanswerable = [r for r in rows if r.get("answerable", True) is False]
    assert len(answerable) == 30 and len(unanswerable) == 10
    assert all(r["question"].strip() and r["evidence"].strip() for r in answerable)
    assert len({r["question"] for r in rows}) == len(rows)
