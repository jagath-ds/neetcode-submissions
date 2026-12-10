class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        a=-1
        for i in matrix:
            for j in range(len(i)-1,-1,-1):
                if(target>i[j]):
                    break
                else:
                    if(i[j]==target):
                        a=1
            if(a==1):
                break
        if(a==1):
            return True
        else:
            return False

