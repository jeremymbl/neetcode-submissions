class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(r, c):
            # cell is well defined? 
            if r < 0 or r>=m or c<0 or c>=n:
                return 0
            # is it water?
            if grid[r][c] == 0:
                return 0
            
            # mark as seen 
            grid[r][c] = 0
            return (1 + dfs(r, c+1) + dfs(r+1, c) + dfs(r, c-1) + dfs(r-1, c))
        
        count = 0
        max_area = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    count += 1
                    area = dfs(i, j)
                    max_area = max(max_area, area)
        return max_area