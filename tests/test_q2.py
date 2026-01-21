"""Tests for Lab 1 Question 2"""

import sys
sys.path.append(".")
import unittest
from unittest.mock import patch, Mock
from src.q2 import set_password

class TestSetPasswordInvalidInvalidValid(unittest.TestCase):
    """Tests a password setting process with two invalid passwords followed by a valid one."""
    @patch('builtins.input', side_effect=['short', 'NoDigitsHere', 'Va1idPa$$word'])
    @patch('builtins.print')
    def test_set_password_invalid_invalid_valid(self, mock_print: Mock, _: Mock) -> None:
        """Tests set_password with two invalid passwords followed by a valid one."""
        set_password()
        expected_calls = [
            unittest.mock.call("Password must be at least 8 characters long"),
            unittest.mock.call("Password must contain at least one digit"),
        ]
        mock_print.assert_has_calls(expected_calls, any_order=True)