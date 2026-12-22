"""Adversarial tests for source-grounded symbolic graph validation."""
import copy
import json
from pathlib import Path
import unittest
from symbolic_evolution import GraphValidationError, validate_graph

DATASET_PATH = Path(__file__).with_name("belial_case_study.json")

class SymbolicGraphTests(unittest.TestCase):
    def setUp(self):
        self.dataset = json.loads(DATASET_PATH.read_text(encoding="utf-8"))

    def test_case_study_dataset_is_valid(self):
        validate_graph(self.dataset)

    def test_missing_claim_provenance_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["claims"][0]["source_ids"]=[]
        with self.assertRaisesRegex(GraphValidationError, "requires at least one source"): validate_graph(data)

    def test_unknown_source_reference_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["claims"][0]["source_ids"]=["S_MISSING"]
        with self.assertRaisesRegex(GraphValidationError, "unknown sources"): validate_graph(data)

    def test_duplicate_claim_id_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["claims"].append(copy.deepcopy(data["claims"][0]))
        with self.assertRaisesRegex(GraphValidationError, "duplicate claim_id"): validate_graph(data)

    def test_unknown_relation_endpoint_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["relations"][0]["to_claim"]="C_MISSING"
        with self.assertRaisesRegex(GraphValidationError, "unknown claim"): validate_graph(data)

    def test_relation_without_evidence_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["relations"][0]["evidence_source_ids"]=[]
        with self.assertRaisesRegex(GraphValidationError, "requires evidence sources"): validate_graph(data)

    def test_relation_with_unknown_evidence_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["relations"][0]["evidence_source_ids"]=["S_MISSING"]
        with self.assertRaisesRegex(GraphValidationError, "unknown sources"): validate_graph(data)

    def test_causal_claim_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["relations"][0]["relation_type"]="causes"
        with self.assertRaisesRegex(GraphValidationError, "not permitted"): validate_graph(data)

    def test_unsupported_relation_type_is_rejected(self):
        data=copy.deepcopy(self.dataset); data["relations"][0]["relation_type"]="mystically_controls"
        with self.assertRaisesRegex(GraphValidationError, "unsupported"): validate_graph(data)

    def test_hypothesis_can_be_preserved_without_being_promoted(self):
        data=copy.deepcopy(self.dataset)
        data["claims"][0]["epistemic_status"]="hypothetical"
        data["claims"][0]["claim_type"]="research_hypothesis"
        validate_graph(data)

if __name__ == "__main__":
    unittest.main()
