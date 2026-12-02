// Problem: Rotting Oranges
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/rotting-oranges/
// Solved on: 2026-12-02T18:04:47.244Z

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        
        row = len(grid)
        col = len(grid[0])

        queue = collections.deque()
        seen = set()
        fresh = 0

        for x in range(row):
            for y in range(col):
                if grid[x][y] == 1:
                    fresh += 1
                elif grid[x][y] == 2:
                    queue.append((x, y))
                    #seen.add((r, c))
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        time = 0

        while queue and fresh:

            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr = dr + r
                    nc = dc + c

                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1:
                        grid[nr][nc] = 2
                        fresh -= 1

                        queue.append((nr, nc))
            time += 1

        return time if fresh == 0 else -1
            
        









        