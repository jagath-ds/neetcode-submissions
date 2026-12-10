class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        a=-1
        for i in matrix:
            for j in range(len(i)-1,-1,-1):
                if(target>i[j] or target<i[0]):
                    break
                else:
                    if(i[j]==target):
                        return True
        return False

