class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m, n = len(grid), len(grid[0])

        def dfs(i, j):

            stack = [(i, j)]

            while stack:
                (i, j) = stack.pop()
                if i < 0 or i >= m or j < 0 or j >= n:
                    continue
                if grid[i][j] == "0":
                    continue
                grid[i][j] = "0"
                stack.append((i, j+1))
                stack.append((i+1, j))
                stack.append((i, j-1))
                stack.append((i-1, j))
            
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    dfs(i, j)

        return count
            


        