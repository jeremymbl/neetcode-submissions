from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def bfs(r, c):
            queue = deque([(r, c)])
            grid[r][c] = "0"

            while queue:
                r, c = queue.popleft()

                for nr, nc in [(r, c+1), (r+1, c),
                               (r, c-1), (r-1, c)]:

                    if nr < 0 or nr >= m or nc < 0 or nc >= n:
                        continue

                    if grid[nr][nc] == "0":
                        continue

                    grid[nr][nc] = "0"
                    queue.append((nr, nc))

        count = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    bfs(i, j)

        return count