// Problem: Keys and Rooms
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/keys-and-rooms/
// Solved on: 2027-01-01T11:38:17.390Z

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        n = len(rooms)
        visited = set()

        queue = collections.deque([0])
        visited.add(0)

        while queue:
            node = queue.popleft()
            
        
            for room in rooms[node]:
                if room not in visited:
                    queue.append(room)
                    visited.add(room)
        
        print(visited)
        return len(visited) == n
