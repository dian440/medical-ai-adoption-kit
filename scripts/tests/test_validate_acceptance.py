"""Tests for scripts/validate_acceptance.py (stdlib unittest only)."""
from __future__ import annotations

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
import validate_acceptance as v  # noqa: E402

EXAMPLE = ROOT / "examples" / "hui-yuan-tu" / "acceptance.json"


class TestValidator(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def test_example_passes(self):
        errors, warnings = v.validate(self.data)
        self.assertEqual(errors, [], f"unexpected errors: {errors}")
        self.assertTrue(any("No requirement has user_tested" in w for w in warnings))

    def test_missing_not_clinical_flag_fails(self):
        d = copy.deepcopy(self.data)
        d["not_clinical_validation"] = False
        errors, _ = v.validate(d)
        self.assertTrue(any("not_clinical_validation" in e for e in errors))

    def test_missing_core_tag_fails(self):
        d = copy.deepcopy(self.data)
        for r in d["requirements"]:
            r["tags"] = [t for t in r.get("tags", []) if t != "review"]
        errors, _ = v.validate(d)
        self.assertTrue(any("core tags" in e for e in errors))

    def test_overclaim_fails(self):
        d = copy.deepcopy(self.data)
        d["requirements"][0]["then"] = "The model is clinically validated and doctors love it."
        errors, _ = v.validate(d)
        self.assertTrue(any("Overclaim" in e for e in errors))

    def test_negated_boundary_sentence_allowed(self):
        d = copy.deepcopy(self.data)
        d["requirements"][0]["then"] = "Only the original is shown; the page says this is not clinically validated."
        errors, _ = v.validate(d)
        self.assertFalse(any("Overclaim" in e for e in errors), errors)

    def test_user_tested_requires_sample_size(self):
        d = copy.deepcopy(self.data)
        d["requirements"][-1]["status"] = "user_tested"
        d["requirements"][-1]["evidence"] = "we tested some users"
        errors, _ = v.validate(d)
        self.assertTrue(any("sample size" in e or "user_tested" in e for e in errors))

    def test_user_tested_with_record_passes(self):
        d = copy.deepcopy(self.data)
        d["requirements"][-1]["status"] = "user_tested"
        d["requirements"][-1]["evidence"] = "U1-U5 record sheet, 2026-12-21, n=5; report in records/"
        errors, _ = v.validate(d)
        self.assertEqual(errors, [])

    def test_bad_id_and_empty_then_fail(self):
        d = copy.deepcopy(self.data)
        d["requirements"][0]["id"] = "X1"
        d["requirements"][1]["then"] = "  "
        errors, _ = v.validate(d)
        self.assertTrue(any("id must look like" in e for e in errors))
        self.assertTrue(any("then" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
