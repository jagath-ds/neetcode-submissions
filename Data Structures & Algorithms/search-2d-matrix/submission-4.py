class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in matrix:
            if(target<i[0]):
                break
            for j in range(len(i)-1,-1,-1):
                if(target>i[j]):
                    break
                else:
                    if(i[j]==target):
                        return True
        return False

