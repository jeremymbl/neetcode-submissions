class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])

        def dfs(r, c):
            # cell is well defined? 
            if r < 0 or r>=m or c<0 or c>=n:
                return
            # is it water?
            if grid[r][c] == "0":
                return
            
            # mark as seen 
            grid[r][c] = "0"
            dfs(r, c+1)
            dfs(r+1, c)
            dfs(r, c-1)
            dfs(r-1, c)
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)
        return count