// Problem: Find the Town Judge
// Platform: leetcode
// Rating/Difficulty: Easy
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/find-the-town-judge/
// Solved on: 2026-12-02T05:54:41.316Z

class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:

        indegree = [0] * (n + 1)
        outdegree = [0] * (n + 1)

        for u, v in trust:
            indegree[v] += 1
            outdegree[u] += 1
        
        print(indegree)
        print(outdegree)

        for i in range(1, n + 1):
            if outdegree[i] == 0 and indegree[i] == n - 1:
                return i

        return - 1


        