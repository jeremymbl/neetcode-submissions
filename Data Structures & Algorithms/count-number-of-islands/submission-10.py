class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # doing it from scratch
        # doing DFS with recursion 
        m, n = len(grid), len(grid[0])

        def dfs(r, c):
            if r < 0 or r >= m or c < 0 or c >= n:
                return
            
            if grid[r][c] == "0":
                return

            grid[r][c] = "0"
            dfs(r, c+1)
            dfs(r+1, c)
            dfs(r, c-1)
            dfs(r-1, c)

        # main loop
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j) # sink the island
        
        return count