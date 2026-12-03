from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        m, n = len(grid), len(grid[0])

        def bfs(i, j):

            queue = deque([(i, j)])

            while queue:
                (i, j) = queue.popleft()
                if i < 0 or i >= m or j < 0 or j >= n:
                    continue
                if grid[i][j] == "0":
                    continue
                grid[i][j] = "0"
                queue.append((i, j+1))
                queue.append((i+1, j))
                queue.append((i, j-1))
                queue.append((i-1, j))
            
        
        count = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    count += 1
                    bfs(i, j)

        return count
            


        