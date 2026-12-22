class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False

        l, h = 0, len(matrix)*len(matrix[0])-1
        while l<=h:
            m = (l+h)//2
            m_row = m//len(matrix[0])
            m_col = m%len(matrix[0])
            
            if matrix[m_row][m_col]==target:
                return True
            elif matrix[m_row][m_col]>target:
                h = m-1
            else:
                l = m+1
        return False