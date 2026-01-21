"""Tests for Lab 1 Question 3"""

import sys
sys.path.append(".")
import unittest
from unittest.mock import patch, Mock
from src.q3 import (
    income_tax_fed,
    income_tax_ca,
    income_tax_ma,
    income_tax_ny,
    calculate_income_tax
)

class TestIncomeTaxFed(unittest.TestCase):
    """Tests for federal income tax calculation"""
    def test_low_income(self: unittest.TestCase) -> None:
        """Tests for low income bracket"""
        self.assertAlmostEqual(income_tax_fed(5000), 5000 * 0.10)

    def test_high_income(self: unittest.TestCase) -> None:
        """Tests for higher income bracket"""
        self.assertAlmostEqual(income_tax_fed(60000), 5426 + (60000 - 47150) * 0.22)

class TestIncomeTaxCA(unittest.TestCase):
    """Tests for California state income tax calculation"""
    def test_low_income(self: unittest.TestCase) -> None:
        """Tests for low income bracket"""
        self.assertAlmostEqual(income_tax_ca(5000), 5000 * 0.01)

    def test_high_income(self: unittest.TestCase) -> None:
        """Tests for higher income bracket"""
        self.assertAlmostEqual(income_tax_ca(60000), 1929.52 + (60000 - 55866) * 0.08)

class TestIncomeTaxMA(unittest.TestCase):
    """Tests for Massachusetts state income tax calculation"""
    def test_any_income(self: unittest.TestCase) -> None:
        """Tests for any income since MA has a flat tax rate"""
        self.assertAlmostEqual(income_tax_ma(5000), 5000 * 0.05)
        self.assertAlmostEqual(income_tax_ma(60000), 60000 * 0.05)

class TestIncomeTaxNY(unittest.TestCase):
    """Tests for New York state income tax calculation"""
    def test_low_income(self: unittest.TestCase) -> None:
        """Tests for low income bracket"""
        self.assertAlmostEqual(income_tax_ny(5000), 5000 * 0.04)

    def test_high_income(self: unittest.TestCase) -> None:
        """Tests for higher income bracket"""
        self.assertAlmostEqual(income_tax_ny(60000), 600 + (60000 - 13900) * 0.055)

class TestCalculateIncomeTax(unittest.TestCase):
    """Tests for calculate_income_tax function"""
    @patch('builtins.input', side_effect=['CA', '60000'])
    @patch('builtins.print')
    def test_calculate_income_tax_ca(self, mock_print: Mock, _: Mock) -> None:
        """Tests calculate_income_tax function for California"""
        calculate_income_tax()
        mock_print.assert_called_with(
            "Your income is $60,000.00 before tax and $49,486.76 " + \
                "after tax. You pay $10,513.24 income tax.")
