class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        ns = sorted(s)
        nt = sorted(t)
        for i in range(len(ns)):
            if ns[i] != nt[i]:
                return False
        return True