class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        def dfs(matrix, row, column):
            # empty cell? 
            if row < 0 or row >= m or column < 0 or column >= n:
                return
            if matrix[row][column] == "0":
                return
            
            matrix[row][column] = "0"
            dfs(matrix, row, column+1)
            dfs(matrix, row+1, column)
            dfs(matrix, row, column-1)
            dfs(matrix, row-1, column)
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    dfs(grid, i, j)
        
        return count