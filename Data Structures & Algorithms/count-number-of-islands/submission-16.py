class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # from scratch
        # DFS with a stack as python list 

        m, n = len(grid), len(grid[0])

        def dfs(r, c):
            stack = [(r, c)]
            while stack:
                (r, c) = stack.pop()
                if r < 0 or r >= m or c < 0 or c >= n:
                    continue
                    
                if grid[r][c] == "0":
                    continue

                grid[r][c] = "0"
                stack.append((r, c+1))
                stack.append((r+1,c))
                stack.append((r, c-1))
                stack.append((r-1, c))


        # main loop
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j) # sink the island
        
        return count
        