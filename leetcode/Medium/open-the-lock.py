// Problem: Open the Lock
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/open-the-lock/
// Solved on: 2026-12-02T23:09:30.557Z

class Solution:
    def openLock(self, deadends: list[str], target: str) -> int:

        
        seen = set(deadends)
        moves = 0

        queue = collections.deque(["0000"])

        if "0000" in seen:
            return -1
        
        seen.add("0000")

        while queue:
            for _ in range(len(queue)):

                code = queue.popleft()

                if code == target:
                    return moves

                for i in range(4):
                    digit = int(code[i])

                    for choice in [1, -1]:
                        new_digit = (digit + choice) % 10

                        neig = (code[:i] + str(new_digit) + code[i + 1:])

                        if neig not in seen:
                            seen.add(neig)
                            queue.append(neig)
            moves += 1
        return -1 






        