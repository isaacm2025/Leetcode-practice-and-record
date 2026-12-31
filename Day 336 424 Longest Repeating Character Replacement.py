'''You are given a string s consisting of only uppercase English characters and an integer k. You can choose up to k characters of the string and replace them with any other uppercase English character.

After performing at most k replacements, return the length of the longest substring which contains only one distinct character.

Example 1:

Input: s = "XYYX", k = 2

Output: 4
Explanation: Either replace the 'X's with 'Y's, or replace the 'Y's with 'X's.

Example 2:

Input: s = "AAABABB", k = 1

Output: 5
Explanation: Replace the first B to get "AAAAABB". A second replacement would be needed to get six consecutive As.

Constraints:

1 <= s.length <= 100,000
0 <= k <= s.length
s consists of only uppercase english characters.
'''

#sw
from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = {}
        res = 0
        l = 0
        maxCount = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            maxCount = max(maxCount, count[s[r]])
            while (r - l + 1) - maxCount > k:
                count[s[l]] -= 1
                l += 1
            res = max(res, r - l + 1)
        return res
#time complexity: O(n) where n is the length of s
#space complexity: O(1) since the count dictionary will have at most 26 entries