# streak_utils.py

from typing import List

def max_positive_run(numbers: List[int]) -> int:
    longest = 0
    current = 0
    for n in numbers:
        if n > 0:
            current += 1
            longest = max(longest, current)
        else:
            current = 0
    return longest
