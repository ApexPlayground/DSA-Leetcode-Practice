// Problem: Time Based Key-Value Store
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/time-based-key-value-store/
// Solved on: 2026-12-24T10:15:17.580Z

class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:

        if key not in self.store or timestamp < self.store[key][0][1]:
            return ""
        

        l = 0
        r = len(self.store[key]) - 1

        while l < r:
            mid = (l + r + 1) // 2

            if self.store[key][mid][1] <= timestamp:
                l = mid
            else:
                r = mid - 1
        
        return self.store[key][l][0]
            
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)