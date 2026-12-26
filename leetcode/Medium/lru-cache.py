// Problem: LRU Cache
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/lru-cache/
// Solved on: 2026-12-26T14:21:15.924Z

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.time = 0

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        self.cache[key] = (self.cache[key][0], self.time)
        self.time += 1
        return self.cache[key][0]

        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key] = (value, self.time)
            self.time += 1
        else:
            if self.cap > 0:
                self.cache[key] = (value, self.time)
                self.time += 1
                self.cap -= 1
            else:
                least_used = min(self.cache, key=lambda x: self.cache[x][1])
                del self.cache[least_used]
                self.cache[key] = (value, self.time)
                self.time += 1


                


        


# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)