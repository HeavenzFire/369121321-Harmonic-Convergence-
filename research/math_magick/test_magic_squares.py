"""Standard-library tests for the mathematical-magick research prototype."""
import unittest

from magic_squares import (
    dihedral_orbit,
    generate_odd_magic_square,
    modular_reduce,
    validate_normal_magic_square,
)


class MagicSquareTests(unittest.TestCase):
    def test_lo_shu_reference_square(self):
        square = generate_odd_magic_square(3)
        self.assertEqual(square, ((8, 1, 6), (3, 5, 7), (4, 9, 2)))
        report = validate_normal_magic_square(square)
        self.assertTrue(report.is_magic)
        self.assertEqual(report.magic_constant, 15)

    def test_odd_orders_have_expected_magic_constant(self):
        for order in (1, 3, 5, 7, 9, 11):
            with self.subTest(order=order):
                report = validate_normal_magic_square(
                    generate_odd_magic_square(order)
                )
                self.assertTrue(report.is_magic)
                self.assertEqual(report.magic_constant, order * (order * order + 1) // 2)

    def test_all_dihedral_transforms_preserve_magic_property(self):
        square = generate_odd_magic_square(5)
        orbit = dihedral_orbit(square)
        self.assertEqual(len(orbit), 8)
        for transformed in orbit:
            self.assertTrue(validate_normal_magic_square(transformed).is_magic)

    def test_corrupted_square_is_rejected(self):
        square = [list(row) for row in generate_odd_magic_square(3)]
        square[0][0] = 99
        self.assertFalse(validate_normal_magic_square(square).is_magic)

    def test_duplicate_values_are_rejected(self):
        square = [list(row) for row in generate_odd_magic_square(3)]
        square[0][0] = square[0][1]
        self.assertFalse(validate_normal_magic_square(square).is_magic)

    def test_even_order_is_explicitly_unsupported(self):
        with self.assertRaises(ValueError):
            generate_odd_magic_square(4)

    def test_invalid_order_types_are_rejected(self):
        with self.assertRaises(TypeError):
            generate_odd_magic_square(3.0)
        with self.assertRaises(TypeError):
            generate_odd_magic_square(True)

    def test_modular_arithmetic_uses_canonical_residues(self):
        self.assertEqual(modular_reduce(-1, 9), 8)
        self.assertEqual(modular_reduce(19, 9), 1)
        with self.assertRaises(ValueError):
            modular_reduce(2, 0)


if __name__ == "__main__":
    unittest.main()
