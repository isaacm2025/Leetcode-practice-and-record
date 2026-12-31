'''Given a string s, find the length of the longest substring without duplicate characters.

A substring is a contiguous sequence of characters within a string.


Example 1:

Input: s = "zxyzxyz"

Output: 3
Explanation: The string "xyz" is the longest without duplicate characters.


Example 2:

Input: s = "xxxx"

Output: 1

Constraints:

0 <= s.length <= 50,000
s may consist of printable ASCII characters.
'''

#sw
from collections import defaultdict
class Solution:
    def length(self, s: str) -> int:
        charSet = set()
        l = 0
        res = 0
        for r in range(len(s)):
            while s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            charSet.add(s[r])
            res = max(res, r - l + 1)
        return res
#time complexity: O(n) where n is the length of s
#space complexity: O(n) where n is the length of s

#op
from collections import defaultdict
class Solution:
    def length(self, s: str) -> int:
        mp = {}
        l = 0
        res = 0
        for r in range(len(s)):
            if s[r] in mp:
                l = max(mp[s[r]], l)
            mp[s[r]] = r + 1
            res = max(res, r - l + 1)
        return res
#time complexity: O(n) where n is the length of s
#space complexity: O(n) where n is the length of s