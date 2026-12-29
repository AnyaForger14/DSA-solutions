# Problem: 3530. Maximum Profit from Valid Topological Order in DAG
# Link: https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag/
# Difficulty: Hard
# Approach: Bitmask DP over subsets of processed nodes. For a mask with
#           pos = mask.bit_count() nodes already placed, the next node i
#           must have all prerequisites (prereq_mask[i]) already in mask,
#           contributing score[i] * pos to the profit.
# Time: O(n * 2^n), Space: O(2^n)

class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        # prereq[v] = bitmask of all u such that u -> v
        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= 1 << u

        size = 1 << n
        NEG_INF = -10**18
        dp = [NEG_INF] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == NEG_INF:
                continue
            pos = mask.bit_count() + 1  # 1-based position for the next node
            for i in range(n):
                bit = 1 << i
                if (mask & bit) == 0 and (prereq[i] & mask) == prereq[i]:
                    nxt = mask | bit
                    cand = cur + score[i] * pos
                    if cand > dp[nxt]:
                        dp[nxt] = cand

        return dp[size - 1]