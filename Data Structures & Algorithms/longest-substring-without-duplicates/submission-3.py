class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, res = 0, 0
        cset = set()
        for i in range(len(s)):
            while s[i] in cset:
                cset.remove(s[l])
                l += 1
            cset.add(s[i])
            res = max(res, i-l+1)

        return res
