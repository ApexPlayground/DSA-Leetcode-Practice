// Problem: Course Schedule
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/course-schedule/
// Solved on: 2026-12-09T16:55:28.329Z

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        n = numCourses
        graph = defaultdict(list)

        indegree = [0] * n

        for u, v in prerequisites:
            graph[v].append(u)
            indegree[u] += 1
        
        queue = collections.deque()

        for i, val in enumerate(indegree):
            if val == 0:
                queue.append(i)
        
        order = []
        while queue:

            curr_course = queue.popleft()

            order.append(curr_course)

            for neig in graph[curr_course]:
                indegree[neig] -= 1

                if indegree[neig] == 0:
                    queue.append(neig)
        
        return len(order) == n






        