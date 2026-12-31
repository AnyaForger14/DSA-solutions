# Problem: 1791. Find Center of Star Graph
# Link: https://leetcode.com/problems/find-center-of-star-graph/
# Difficulty: Easy
# Approach: In a valid star graph, the center node must be incident to every
#           edge, so it is the unique node shared between the first two edges.
# Time: O(1), Space: O(1)

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u, v = edges[0]
        return u if u in edges[1] else v