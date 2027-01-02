
# Problem: 1796. Second Largest Digit in a String
# Link: https://leetcode.com/problems/second-largest-digit-in-a-string/
# Difficulty: Easy
# Approach: Collect the distinct digits, sort them in descending order and return the
#           second one (or -1 if there are fewer than two distinct digits).
# Time: O(n), Space: O(1)

class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted({int(ch) for ch in s if ch.isdigit()}, reverse=True)
        return digits[1] if len(digits) >= 2 else -1