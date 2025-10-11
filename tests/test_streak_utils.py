# tests/test_streak_utils.py
import pytest
from streak_utils import max_positive_run

def test_empty_input():
    assert max_positive_run([]) == 0

def test_all_positive_values():
    assert max_positive_run([1, 1, 1]) == 3

def test_multiple_streaks():
    data = [2, 3, -1, 5, 6, 7, 0, 4]
    assert max_positive_run(data) == 3

def test_zeros_and_negatives():
    data = [0, -2, 1, 2, -1, 1, 2, 3, 0]
    assert max_positive_run(data) == 3
