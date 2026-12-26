// Problem: LRU Cache
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/lru-cache/
// Solved on: 2026-12-26T15:43:45.907Z

class Node:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}

        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def insert(self, node):
        temp = self.tail.prev

        temp.next = node
        node.prev = temp

        node.next = self.tail
        self.tail.prev = node

    def delete(self, node):
        prev = node.prev
        nxt = node.next

        prev.next = nxt
        nxt.prev = prev

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        self.delete(node)
        self.insert(node)
        return node.value

    def put(self, key: int, value: int) -> None:
        new_node = Node(key, value)

        if key in self.cache:
            curr_node = self.cache[key]
            curr_node.value = value
            
            self.delete(curr_node)
            self.insert(curr_node)
        else:
            if self.cap > 0:

                # add new stuff
                self.cache[key] = new_node
                self.insert(new_node)

                # update capacity
                self.cap -= 1
            else:
                least_used = self.head.next

                # remove old stuff
                self.delete(least_used)
                del self.cache[least_used.key]

                # add new stuff
                self.cache[key] = new_node
                self.insert(new_node)



                
    



# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)