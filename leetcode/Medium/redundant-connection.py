// Problem: Redundant Connection
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/redundant-connection/
// Solved on: 2026-12-09T08:44:51.812Z

class DSU:
    def __init__(self):
        self.parent = {}
        self.rank = {}
    
    def add(self, node):
        if node not in self.parent:
            self.parent[node] = node
            self.rank[node] = 0
    
    def find(self, node):
        self.add(node)

        if self.parent[node] != node:
            self.parent[node] = self.find(self.parent[node])
        
        return self.parent[node]
    
    def union(self, node1, node2):
        root1 = self.find(node1)
        root2 = self.find(node2)

        if root1 == root2:
            return False
        
        if self.rank[root2] > self.rank[root1]:
            root1, root2 = root2, root1
        
        self.parent[root2] = root1

        if self.rank[root2] == self.rank[root1]:
            self.rank[root1] += 1
        
        return True

class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:

        uf = DSU()

        for start, end in edges:
            if not uf.union(start, end):
                return [start, end]


        