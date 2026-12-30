'''You are given an integer array heights where heights[i] represents the height of the 
i
t
h
i 
th
  bar.

Choose two bars to form the sides of a container. Its width is the distance between their indices and its height is the height of the shorter bar. Ignore any bars in between. Return the maximum amount of water a container can store.


Example 1:



Input: heights = [1,7,2,5,4,7,3,6]

Output: 36
Explanation: The bars at indices 1 and 7 have heights 7 and 6. The container has width 7 - 1 = 6 and height min(7, 6) = 6, so it can store 6 * 6 = 36 units of water. This is the maximum possible area.


Example 2:

Input: heights = [2,2,2]

Output: 4

Constraints:

2 <= heights.length <= 100,000
0 <= heights[i] <= 10,000
'''

#bf
from typing import List
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        for i in range(len(heights)):
            for j in range(i + 1, len(heights)):
                res = max(res, min(heights[i], heights[j]) * (j - i))
        return res
#time complexity: O(n^2) where n is the length of heights
#space complexity: O(1)

#two pointers
from typing import List
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        res = 0
        l, r = 0, len(heights) - 1
        while l < r:
            area = min(heights[l], heights[r]) * (r - l)
            res = max(res, area)
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        return res
#time complexity: O(n) where n is the length of heights
#space complexity: O(1)