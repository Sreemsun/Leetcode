class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        si, ei = 0, (m*n)-1
        while si <= ei :
            mid = (si + ei) // 2
            row, col = mid // n, mid % n 
            if matrix[row][col] == target :
                return True
            elif matrix[row][col] < target :
                si = mid +1
            else :
                ei = mid - 1
        return False