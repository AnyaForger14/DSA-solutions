# Problem: 278. First Bad Version
# Link: https://leetcode.com/problems/first-bad-version/
# Difficulty: Easy
# Approach: Binary search on the boundary between good and bad versions.
# Time: O(log n), Space: O(1)

# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        lo, hi = 1, n
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if isBadVersion(mid):
                hi = mid                     # mid might be the first bad one
            else:
                lo = mid + 1                 # first bad one is after mid
        return lo