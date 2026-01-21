"""Tests for Lab 1 Question 1"""

import sys
sys.path.append(".")
import unittest
from unittest.mock import patch, Mock
from src.q1 import validate_password

class TestValidPassword(unittest.TestCase):
    """Tests for valid passwords."""
    @patch('builtins.print')
    def test_valid_password(self: unittest.TestCase, mock_print: Mock) -> None:
        """Tests a valid password."""
        self.assertTrue(validate_password("Valid1A!"))
        mock_print.assert_not_called()

class TestTooShort(unittest.TestCase):
    """Tests for passwords that are too short."""
    @patch('builtins.print')
    def test_too_short(self: unittest.TestCase, mock_print: Mock) -> None:
        """Tests a password that is too short."""
        self.assertFalse(validate_password("V1!a"))
        mock_print.assert_called_with("Password must be at least 8 characters long")

class TestNoUppercase(unittest.TestCase):
    """Tests for passwords with no uppercase letters."""
    @patch('builtins.print')
    def test_no_uppercase(self: unittest.TestCase, mock_print: Mock) -> None:
        """Tests a password with no uppercase letters."""
        self.assertFalse(validate_password("valid1!2"))
        mock_print.assert_called_with("Password must contain at least one uppercase letter")

class TestNoLowercase(unittest.TestCase):
    """Tests for passwords with no lowercase letters."""
    @patch('builtins.print')
    def test_no_lowercase(self: unittest.TestCase, mock_print: Mock) -> None:
        """Tests a password with no lowercase letters."""
        self.assertFalse(validate_password("VALID1!2"))
        mock_print.assert_called_with("Password must contain at least one lowercase letter")

class TestNoDigit(unittest.TestCase):
    """Tests for passwords with no digits."""
    @patch('builtins.print')
    def test_no_digit(self: unittest.TestCase, mock_print: Mock) -> None:
        """Tests a password with no digits."""
        self.assertFalse(validate_password("Valid!!!"))
        mock_print.assert_called_with("Password must contain at least one digit")

class TestNoSpecialCharacter(unittest.TestCase):
    """Tests for passwords with no special characters."""
    @patch('builtins.print')
    def test_no_special_character(self: unittest.TestCase, mock_print: Mock) -> None:
        """Tests a password with no special characters."""
        self.assertFalse(validate_password("Valid123"))
        mock_print.assert_called_with(
            "Password must contain at least one special character from !@#$%^&*")

class TestMultipleFailures(unittest.TestCase):
    """Tests for passwords that fail multiple requirements."""
    @patch('builtins.print')
    def test_multiple_failures(self: unittest.TestCase, mock_print: Mock) -> None:
        """Tests a password that fails multiple requirements."""
        self.assertFalse(validate_password("short"))
        expected_calls = [
            unittest.mock.call("Password must be at least 8 characters long"),
            unittest.mock.call("Password must contain at least one uppercase letter"),
            unittest.mock.call("Password must contain at least one digit"),
            unittest.mock.call(
                "Password must contain at least one special character from !@#$%^&*"),
        ]
        mock_print.assert_has_calls(expected_calls, any_order=True)
