class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        n, p = len(grid), len(grid[0])

        def dfs(i, j):
            area = 0
            stack = [(i, j)]
            while stack:
                i, j = stack.pop()
                if i < 0 or i >= n or j < 0 or j >= p:
                    continue
                if grid[i][j] == 0:
                    continue
                grid[i][j] = 0
                area += 1
                stack.append((i, j+1))
                stack.append((i+1, j))
                stack.append((i, j-1))
                stack.append((i-1, j))
            return area
        
        max_area = 0
        for i in range(n):
            for j in range(p):
                if grid[i][j] == 1:
                    max_area = max(max_area, dfs(i, j))
        return max_area