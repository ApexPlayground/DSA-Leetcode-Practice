// Problem: Surrounded Regions
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/surrounded-regions/
// Solved on: 2026-12-02T21:03:49.556Z

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        row = len(board)
        col = len(board[0])
        queue = collections.deque()
        seen = set()

        for i in range(row):
            for j in range(col):
                if (i == 0 or j == 0 or i == row - 1 or j == col -1):
                    if board[i][j] == "O":
                        board[i][j] = "z"
                        queue.append((i, j))
                        seen.add((i, j))

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while queue:
            x, y = queue.popleft()
            
            for dx, dy in directions:
                nx = dx + x
                ny = dy + y

                if 0 <= nx < row and 0 <= ny < col and (nx, ny) not in seen and board[nx][ny] == "O":
                    board[nx][ny] = "z"
                   
                    seen.add((nx, ny))
                    queue.append((nx, ny))
        
        for r in range(row):
            for c in range(col):
                if board[r][c] == "O":
                    board[r][c] = "X"
                
                if board[r][c] == "z":
                    board[r][c] = "O"
                    

        
        
       

        

        