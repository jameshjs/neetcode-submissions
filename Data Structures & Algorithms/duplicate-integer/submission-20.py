class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        tnums=sorted(nums)
        for i in range(len(tnums)-1):
            if tnums[i] == tnums[i+1]:
                return True
        return False
        