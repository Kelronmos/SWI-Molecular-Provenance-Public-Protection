from pathlib import Path
import json
import unittest

ROOT = Path(__file__).resolve().parents[1]

class ResearchInvariantTests(unittest.TestCase):
    def test_demo_data_is_explicitly_synthetic(self):
        records = json.loads((ROOT / "data/demo/samples.json").read_text())
        self.assertTrue(records)
        self.assertTrue(all(r["record_type"] == "synthetic_demo" for r in records))
        self.assertTrue(all("No physical sample measured" in r["uncertainty_note"] for r in records))

    def test_no_source_attribution_from_demo_links(self):
        links = json.loads((ROOT / "data/demo/provenance-links.json").read_text())
        self.assertTrue(all(x["relationship"] == "possible_similarity_to" for x in links))
        self.assertTrue(all("No manufacturer" in " ".join(x["limitations"]) for x in links))

    def test_evidence_states_preserve_unknown(self):
        schema = json.loads((ROOT / "schemas/sample-record.schema.json").read_text())
        states = schema["properties"]["evidence_state"]["enum"]
        self.assertIn("UNKNOWN", states)
        self.assertIn("NOT_ASSESSED", states)
        self.assertIn("NOT_APPLICABLE", states)

if __name__ == "__main__":
    unittest.main()
