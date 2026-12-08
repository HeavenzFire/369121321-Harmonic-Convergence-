# Symbolic Evolution Engine — first research dataset

This dataset models how *beliyya'al* is represented in selected textual
witnesses and how those representations differ over time. It does not assume
that every witness describes one unchanged entity or that later authors
directly depended on earlier texts.

## Evidence policy

- Every claim cites at least one source record.
- Every relation cites evidence and uses a controlled relation type.
- Textual observations are separated from scholarly interpretations and
  research hypotheses.
- Etymology remains marked disputed where scholarship is inconclusive.
- Lexical continuity is not proof of direct literary dependence.
- Causal, supernatural, and physical-effect relations are rejected.

## Dataset

`belial_case_study.json` contains source records, claims, and typed relations.
It includes a separate John Dee / *Heptarchia Mystica* record to test the same
data model. No relationship between Dee's manuscript and Belial is asserted
by the cited catalogue or transcription.

Primary anchors include the Hebrew transcriptions of the Community Rule
(1QS) and War Scroll (1QM), Johann Weyer's *Pseudomonarchia Daemonum* (§23),
Reginald Scot's 1584 transmission, and the British Library catalogue for
Sloane MS 3191. Secondary sources are identified in the dataset.

## Run

From this directory:

    python -m unittest -v test_symbolic_evolution.py

No third-party dependencies are required.

## Dee manuscript separation

The dataset distinguishes Sloane MS 3191, whose fols. 32r–51r contain the
seven-chapter *Heptarchia Mystica*, from Sloane MS 3188, the earlier Actions
records. Christopher Whitby's University of Birmingham thesis discusses a
49-spirit table in the Sloane MS 3188 material, arranged as seven septenaries
with a king and prince in each. These structures must not be merged or
reassigned between manuscripts without folio-level evidence.
