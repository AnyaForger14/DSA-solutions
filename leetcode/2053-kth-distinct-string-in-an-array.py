# Problem: 2053. Kth Distinct String in an Array
# Link: https://leetcode.com/problems/kth-distinct-string-in-an-array/
# Difficulty: Easy
# Approach: Count every string, then scan the array in order and return the k-th
#           string whose count is 1.
# Time: O(n), Space: O(n)

from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = Counter(arr)
        for s in arr:                  # keep the original order
            if count[s] == 1:
                k -= 1
                if k == 0:
                    return s
        return ""