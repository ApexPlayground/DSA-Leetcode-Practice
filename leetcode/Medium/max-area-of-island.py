// Problem: Max Area of Island
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/max-area-of-island/
// Solved on: 2026-12-02T07:02:51.996Z

class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        row = len(grid)
        col = len(grid[0])

        seen = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(r, c):
            area = 1

            if r < 0 or r >= row or c < 0 or c >= col or (r, c) in seen or grid[r][c] == 0:
                return 0
            
            seen.add((r, c))

            for dr, dc in directions:
                nr = dr + r
                nc = dc + c

                area += dfs(nr, nc)
            
            return area
        
        best = 0
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1 or (i, j) not in seen:
                    best = max(best, dfs(i, j))
        
        return best



        