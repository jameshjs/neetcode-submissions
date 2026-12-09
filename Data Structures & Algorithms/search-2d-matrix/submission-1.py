class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for r in range(len(matrix)-1,-1,-1):
            if matrix[r][0]>target:
                continue
            else:
                for n in matrix[r]:
                    if target == n:
                        return True
                return False
        return False