# tests/test_streak.py
import pytest
from streak import longest_positive_streak

def test_empty_input():
    assert longest_positive_streak([]) == 0

def test_all_positive_values():
    assert longest_positive_streak([1, 1, 1]) == 3

def test_multiple_streaks():
    data = [2, 3, -1, 5, 6, 7, 0, 4]
    assert longest_positive_streak(data) == 3

def test_zeros_and_negatives():
    data = [0, -2, 1, 2, -1, 1, 2, 3, 0]
    assert longest_positive_streak(data) == 3
