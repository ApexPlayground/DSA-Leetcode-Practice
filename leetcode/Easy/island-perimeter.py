// Problem: Island Perimeter
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/island-perimeter/
// Solved on: 2026-11-30T21:12:19.964Z

class Solution:
    def islandPerimeter(self, grid: list[list[int]]) -> int:
        row, col = len(grid), len(grid[0])

        seen = set()
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        perimeter = 0

        def dfs(r, c):
            nonlocal perimeter

            if (r, c) in seen:
                return
            
            seen.add((r, c))
            
            for dr, dc in directions:
                nr = dr + r
                nc = dc + c

                if nr < 0 or nr >= row or nc < 0 or nc >= col:
                    perimeter += 1
                elif grid[nr][nc] == 0:
                    perimeter += 1
                else:
                    dfs(nr, nc)
        
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 1 and (i, j) not in seen:
                    dfs(i, j)
        
        return perimeter




        