class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sarr  = []
        tarr = []
        for i in s:
            sarr.append(i)
        for i in t:
            tarr.append(i)
        sarr.sort()
        tarr.sort()
        if len(sarr) != len(tarr):
            return False
        for i in range(len(sarr)):
            if sarr[i] != tarr[i]:
                return False
        return True