class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        
        m, n = len(grid), len(grid[0])

        def dfs(i, j):
            stack = [(i, j)]
            area = 0
            while stack:
                i, j = stack.pop()
                if i<0 or i>=m or j<0 or j>=n or grid[i][j] == 0:
                    continue
                
                grid[i][j] = 0
                area += 1
                stack.append((i, j+1))
                stack.append((i+1, j))
                stack.append((i, j-1))
                stack.append((i-1, j))
            return area
        
        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    res = max(res, dfs(i, j))
        
        return res
            

