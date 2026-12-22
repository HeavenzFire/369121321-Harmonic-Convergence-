"""Exact, deterministic primitives for classical normal magic squares.

This module is deliberately limited to finite, verifiable mathematics.
It does not model physical resonance or make claims about supernatural effects.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class MagicSquareReport:
    order: int
    magic_constant: int
    row_sums: tuple[int, ...]
    column_sums: tuple[int, ...]
    diagonal_sums: tuple[int, int]
    values_unique: bool
    values_in_range: bool

    @property
    def is_magic(self) -> bool:
        target = self.magic_constant
        return (
            self.values_unique
            and self.values_in_range
            and all(total == target for total in self.row_sums)
            and all(total == target for total in self.column_sums)
            and all(total == target for total in self.diagonal_sums)
        )


def generate_odd_magic_square(order: int) -> tuple[tuple[int, ...], ...]:
    """Generate a normal magic square of odd order using the Siamese method."""
    if isinstance(order, bool) or not isinstance(order, int):
        raise TypeError("order must be an integer")
    if order < 1 or order % 2 == 0:
        raise ValueError("order must be a positive odd integer")

    square = [[0] * order for _ in range(order)]
    row, col = 0, order // 2

    for value in range(1, order * order + 1):
        square[row][col] = value
        next_row = (row - 1) % order
        next_col = (col + 1) % order
        if square[next_row][next_col]:
            row = (row + 1) % order
        else:
            row, col = next_row, next_col

    return tuple(tuple(line) for line in square)


def validate_normal_magic_square(
    square: Sequence[Sequence[int]],
) -> MagicSquareReport:
    """Check shape, normal values 1..n², and all row/column/diagonal sums."""
    if not square:
        raise ValueError("square must not be empty")
    order = len(square)
    if any(len(row) != order for row in square):
        raise ValueError("square must be n by n")
    if any(isinstance(value, bool) or not isinstance(value, int)
           for row in square for value in row):
        raise TypeError("all square entries must be integers")

    flat = [value for row in square for value in row]
    target = order * (order * order + 1) // 2
    rows = tuple(sum(row) for row in square)
    columns = tuple(sum(square[r][c] for r in range(order))
                    for c in range(order))
    diagonals = (
        sum(square[i][i] for i in range(order)),
        sum(square[i][order - 1 - i] for i in range(order)),
    )
    return MagicSquareReport(
        order=order,
        magic_constant=target,
        row_sums=rows,
        column_sums=columns,
        diagonal_sums=diagonals,
        values_unique=len(set(flat)) == len(flat),
        values_in_range=sorted(flat) == list(range(1, order * order + 1)),
    )


def dihedral_orbit(square: Sequence[Sequence[int]]) -> tuple[tuple[tuple[int, ...], ...], ...]:
    """Return the unique rotations/reflections (D4 orbit) of a square matrix."""
    if not square or any(len(row) != len(square) for row in square):
        raise ValueError("square must be a non-empty n by n matrix")

    current = tuple(tuple(row) for row in square)
    variants = set()
    for _ in range(4):
        variants.add(current)
        variants.add(tuple(tuple(reversed(row)) for row in current))
        current = tuple(
            tuple(current[len(current) - 1 - r][c] for r in range(len(current)))
            for c in range(len(current))
        )
    return tuple(sorted(variants))


def modular_reduce(value: int, modulus: int) -> int:
    """Return the canonical residue in 0..modulus-1."""
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError("value must be an integer")
    if isinstance(modulus, bool) or not isinstance(modulus, int):
        raise TypeError("modulus must be an integer")
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    return value % modulus
