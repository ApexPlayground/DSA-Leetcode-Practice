// Problem: Pacific Atlantic Water Flow
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/pacific-atlantic-water-flow/
// Solved on: 2026-12-02T19:06:50.035Z

from collections import deque
class Solution:
    def pacificAtlantic(self, heights: list[list[int]]) -> list[list[int]]:
        row = len(heights)
        col = len(heights[0])

        pacific_set = set()
        atlantic_set = set()

        pacific_queue = deque()
        atlantic_queue = deque()

        for r in range(row):
            for c in range(col):
                if r == 0 or c == 0:
                    pacific_queue.append((r, c))
                    pacific_set.add((r, c))

                
                if r == row - 1 or c == col - 1:
                    atlantic_queue.append((r, c))
                    atlantic_set.add((r, c))
        
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        def bfs(queue: deque, seen: set):

            while queue: 
                x, y = queue.popleft()

                for dx, dy in directions:
                    nx = dx + x
                    ny = dy + y

                    if 0 <= nx < row and 0 <= ny < col and (nx, ny) not in seen and heights[nx][ny] >= heights[x][y]:
                        seen.add((nx, ny))
                        queue.append((nx, ny))
        
        bfs(pacific_queue, pacific_set)
        bfs(atlantic_queue, atlantic_set)

        return list(pacific_set & atlantic_set)


            


                



        