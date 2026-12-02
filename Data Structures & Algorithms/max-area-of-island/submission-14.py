class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(r, c):
            stack = [(r, c)]
            area = 0

            while stack:
                r, c = stack.pop()

                if r < 0 or r >= m or c < 0 or c >= n:
                    continue

                if grid[r][c] == 0:
                    continue

                grid[r][c] = 0
                area += 1

                stack.append((r, c+1))
                stack.append((r+1, c))
                stack.append((r, c-1))
                stack.append((r-1, c))

            return area

        max_area = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    max_area = max(max_area, dfs(i, j))

        return max_area