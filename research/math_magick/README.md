# Mathematical Magick — formal research prototype

This is a small, reproducible mathematical core for investigating number grids,
symmetry, modular arithmetic, and symbolic structures found in historical
esoteric manuscripts.

The word *magick* describes the historical and symbolic research context. The
software computes ordinary, testable mathematics; it does not establish
supernatural causation, physical resonance, healing effects, or hidden forces.

## Included

- Deterministic generation of **normal odd-order magic squares** using the
  Siamese method.
- Verification of uniqueness, value range, row/column sums, and both main
  diagonals.
- The eight possible rotations/reflections (the dihedral group D4) of a square.
- Canonical modular reduction for integer arithmetic.
- Standard-library unit tests; no third-party runtime dependencies.

For an order n, the normal magic constant is:

    M = n(n² + 1) / 2

The current generator intentionally supports positive odd orders only. Even
orders require separate algorithms and are not silently approximated.

## Run tests

From this directory:

    python -m unittest -v test_magic_squares.py

## Research boundaries

This prototype is a mathematical foundation, **not a reconstruction of John
Dee's Heptarchia Mystica**. Any historical reconstruction must cite a specific
manuscript/transcription, preserve uncertain readings, and keep editorial
interpretation separate from source data.

A future stage can add source-grounded symbolic tables, exact letter-number
mappings, graph relationships, and cryptographic checksums for transcription
integrity. It must not infer that numerical coincidences demonstrate physical
or supernatural mechanisms.
