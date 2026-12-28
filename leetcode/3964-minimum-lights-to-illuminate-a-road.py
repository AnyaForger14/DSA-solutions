# Problem: 3964. Minimum Lights to Illuminate a Road
# Link: https://leetcode.com/problems/minimum-lights-to-illuminate-a-road/
# Difficulty: Medium
# Approach: Mark positions lit by existing bulbs using a difference array. Then scan
#           left to right: at the first dark position p place a bulb at p + 1
#           (covers p..p+2), count it and jump 3 positions ahead.
# Time: O(n), Space: O(n)
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)

        # difference array: mark every position lit by an existing bulb
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n - 1, i + v) + 1] -= 1

        lit = [False] * n
        cur = 0
        for i in range(n):
            cur += diff[i]
            lit[i] = cur > 0

        # greedy: first dark position p -> put a bulb at p + 1 (covers p, p+1, p+2)
        count = 0
        i = 0
        while i < n:
            if lit[i]:
                i += 1
            else:
                count += 1
                i += 3
        return count