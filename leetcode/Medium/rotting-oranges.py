// Problem: Rotting Oranges
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/rotting-oranges/
// Solved on: 2026-12-09T17:44:48.016Z

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:

        row = len(grid)
        col = len(grid[0])

        queue = collections.deque()
        fresh = 0


        for r in range(row):
            for c in range(col):
                if grid[r][c] == 2:
                    queue.append((r, c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        time = 0
        while queue and fresh:

            size = len(queue)

            for _ in range(size):
                x, y = queue.popleft()

                for dx, dy in directions:
                    nx = dx + x
                    ny = dy + y

                    if (0 <= nx < row) and (0 <= ny < col) and grid[nx][ny] == 1:
                        grid[nx][ny] = 2
                        queue.append((nx, ny))
                        fresh -= 1 
            time += 1
        
        return time if fresh == 0 else -1







        