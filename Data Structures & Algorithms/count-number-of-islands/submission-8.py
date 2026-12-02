from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def bfs(r, c):
            queue = deque([(r, c)])

            while queue:
                r, c = queue.popleft()

                if r < 0 or r >= m or c < 0 or c >= n:
                    continue

                if grid[r][c] == "0":
                    continue

                grid[r][c] = "0"

                queue.append((r, c+1))
                queue.append((r+1, c))
                queue.append((r, c-1))
                queue.append((r-1, c))

        count = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    bfs(i, j)

        return count