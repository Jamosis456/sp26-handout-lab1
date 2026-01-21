"""Tests for Lab 1 Question 4"""

import sys
sys.path.append(".")
import unittest
from src.q4 import most_common_letter

class TestBasicCases(unittest.TestCase):
    """Tests for basic cases"""
    def test_basic_cases(self: unittest.TestCase) -> None:
        """Tests for basic cases"""
        self.assertEqual(most_common_letter("Hello World!"), 'l')
        self.assertEqual(most_common_letter("aabbcc"), 'a')
        self.assertEqual(most_common_letter("abcABC"), 'a')

class TestTieCases(unittest.TestCase):
    """Tests for tie cases"""
    def test_tie_cases(self: unittest.TestCase) -> None:
        """Tests for tie cases"""
        self.assertEqual(most_common_letter("aabbccddeeff"), 'a')
        self.assertEqual(most_common_letter("xyzXYZ"), 'x')

class TestNoLetters(unittest.TestCase):
    """Tests for strings with no letters"""
    def test_no_letters(self: unittest.TestCase) -> None:
        """Tests for strings with no letters"""
        self.assertIsNone(most_common_letter("1234567890"))
        self.assertIsNone(most_common_letter("!@#$%^&*()"))

class TestMixedCases(unittest.TestCase):
    """Tests for mixed and edge cases"""
    def test_mixed_cases(self: unittest.TestCase) -> None:
        """Tests for mixed and edge cases"""
        self.assertEqual(most_common_letter(
            "AaBbCcDdEeFfGgHhIiJjKkLlMmNnOoPpQqRrSsTtUuVvWwXxYyZz"), 'a')
        self.assertEqual(most_common_letter("The quick brown fox jumps over the lazy dog."), 'o')
