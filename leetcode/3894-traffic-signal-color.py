# Problem: 3894. Traffic Signal Color
# Link: https://leetcode.com/problems/traffic-signal-color/
# Difficulty: Easy
# Approach: Direct condition checks in the order given by the problem.
# Time: O(1), Space: O(1)

class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        if timer == 30:
            return "Orange"
        if 30 < timer <= 90:
            return "Red"
        return "Invalid"