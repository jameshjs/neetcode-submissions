class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        dic = defaultdict(int)
        for i in range(len(numbers)):
            tmp = target - numbers[i]
            if dic[tmp]:
                return [dic[tmp], i + 1]
            dic[numbers[i]] = i + 1
        return []