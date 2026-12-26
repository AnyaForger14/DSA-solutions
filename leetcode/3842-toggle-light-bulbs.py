# Problem: 3842. Toggle Light Bulbs
# Link: https://leetcode.com/problems/toggle-light-bulbs/
# Difficulty: Easy
# Approach: Keep a set of bulbs that are on; toggle membership for every element.
# Time: O(n log n), Space: O(n)

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        on = set()
        for b in bulbs:
            if b in on:
                on.remove(b)      # on -> off
            else:
                on.add(b)         # off -> on
        return sorted(on)