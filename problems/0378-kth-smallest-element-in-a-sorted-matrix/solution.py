class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        temp = []

        for i in range(len(matrix)):
            temp.extend(matrix[i])
            
        temp.sort()
        return temp[k - 1]
        


        


        
