from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        fresh = 0
        minutes = 0
        queue = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((i, j))
                elif grid[i][j] == 1:
                    fresh += 1
        
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        while queue and fresh > 0:
            for _ in range(len(queue)):
                i, j = queue.popleft()
                for di, dj in directions:
                    ni, nj = i+di, j+dj
                    if ni < 0 or ni >= m or nj < 0 or nj >= n or grid[ni][nj] == 2 or grid[ni][nj] == 0:
                        continue
                    grid[ni][nj] = 2
                    fresh -= 1
                    queue.append((ni, nj))
            minutes += 1
        return minutes if fresh == 0 else -1

        