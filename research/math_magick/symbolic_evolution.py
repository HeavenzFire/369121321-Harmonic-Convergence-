"""Source-grounded symbolic-history graph validation."""
from __future__ import annotations
from typing import Any, Mapping

SOURCE_TYPES = {"primary_text", "manuscript_catalogue", "scholarly_study", "lexical_reference"}
CLAIM_TYPES = {"textual_observation", "scholarly_interpretation", "research_hypothesis"}
EPISTEMIC_STATUSES = {"documented", "disputed", "interpretive", "hypothetical"}
RELATION_TYPES = {"chronologically_precedes", "shares_lexeme_with", "later_attestation_of", "contrasts_with", "is_catalogued_in"}
FORBIDDEN_RELATIONS = {"causes", "caused_by", "proves", "demonstrates_physical_effect"}

class GraphValidationError(ValueError):
    """Raised when a symbolic-history graph violates its provenance contract."""

def _required_text(record: Mapping[str, Any], field: str, context: str) -> None:
    value = record.get(field)
    if not isinstance(value, str) or not value.strip():
        raise GraphValidationError(f"{context}.{field} must be a non-empty string")

def _unique_records(records: Any, id_field: str, context: str) -> dict[str, Mapping[str, Any]]:
    if not isinstance(records, list):
        raise GraphValidationError(f"{context} must be a list")
    indexed = {}
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise GraphValidationError(f"{context}[{index}] must be an object")
        identifier = record.get(id_field)
        if not isinstance(identifier, str) or not identifier.strip():
            raise GraphValidationError(f"{context}[{index}].{id_field} must be non-empty")
        if identifier in indexed:
            raise GraphValidationError(f"duplicate {id_field}: {identifier}")
        indexed[identifier] = record
    return indexed

def validate_graph(dataset: Mapping[str, Any]) -> None:
    """Validate provenance, controlled vocabularies, and graph endpoints."""
    if not isinstance(dataset, Mapping):
        raise GraphValidationError("dataset must be an object")
    sources = _unique_records(dataset.get("sources"), "source_id", "sources")
    claims = _unique_records(dataset.get("claims"), "claim_id", "claims")
    relations = _unique_records(dataset.get("relations"), "relation_id", "relations")
    for sid, source in sources.items():
        for field in ("title", "date_label", "locator", "citation_note"):
            _required_text(source, field, f"source[{sid}]")
        if source.get("source_type") not in SOURCE_TYPES:
            raise GraphValidationError(f"source[{sid}].source_type is unsupported")
    for cid, claim in claims.items():
        for field in ("subject", "predicate", "object", "period", "note"):
            _required_text(claim, field, f"claim[{cid}]")
        if claim.get("claim_type") not in CLAIM_TYPES:
            raise GraphValidationError(f"claim[{cid}].claim_type is unsupported")
        if claim.get("epistemic_status") not in EPISTEMIC_STATUSES:
            raise GraphValidationError(f"claim[{cid}].epistemic_status is unsupported")
        refs = claim.get("source_ids")
        if not isinstance(refs, list) or not refs:
            raise GraphValidationError(f"claim[{cid}] requires at least one source")
        if any(not isinstance(x, str) for x in refs):
            raise GraphValidationError(f"claim[{cid}] source references must be strings")
        if len(set(refs)) != len(refs):
            raise GraphValidationError(f"claim[{cid}] has duplicate source references")
        missing = set(refs) - sources.keys()
        if missing:
            raise GraphValidationError(f"claim[{cid}] references unknown sources: {sorted(missing)}")
    for rid, relation in relations.items():
        for field in ("from_claim", "to_claim", "relation_type", "note"):
            _required_text(relation, field, f"relation[{rid}]")
        kind = relation["relation_type"]
        if kind in FORBIDDEN_RELATIONS:
            raise GraphValidationError(f"causal/physical relation is not permitted: {kind}")
        if kind not in RELATION_TYPES:
            raise GraphValidationError(f"relation[{rid}].relation_type is unsupported")
        if relation["from_claim"] not in claims or relation["to_claim"] not in claims:
            raise GraphValidationError(f"relation[{rid}] references an unknown claim")
        refs = relation.get("evidence_source_ids")
        if not isinstance(refs, list) or not refs:
            raise GraphValidationError(f"relation[{rid}] requires evidence sources")
        if any(not isinstance(x, str) for x in refs):
            raise GraphValidationError(f"relation[{rid}] evidence references must be strings")
        if len(set(refs)) != len(refs):
            raise GraphValidationError(f"relation[{rid}] has duplicate evidence references")
        missing = set(refs) - sources.keys()
        if missing:
            raise GraphValidationError(f"relation[{rid}] references unknown sources: {sorted(missing)}")
        if relation.get("epistemic_status") not in {"documented", "interpretive"}:
            raise GraphValidationError(f"relation[{rid}].epistemic_status must be documented or interpretive")
