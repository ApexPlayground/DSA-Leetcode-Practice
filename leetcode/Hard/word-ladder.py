// Problem: Word Ladder
// Platform: leetcode
// Rating/Difficulty: Hard
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/word-ladder/
// Solved on: 2026-12-10T04:59:57.399Z

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:

        words = set(wordList)

        if endWord not in words:
            return 0
        
        step = 1

        queue = collections.deque([(beginWord, 1)])
        seen = {beginWord}

        while queue:

            curr, step = queue.popleft()

            if curr == endWord:
                return step
            
            for i in range(len(curr)):

                for sub in "abcdefghijklmnopqrstuvwxyz":
                    newword = curr[:i] + sub + curr[i + 1:]
                
                    if newword in words and newword not in seen:
                        queue.append((newword, step + 1))
                        seen.add(newword)
        return 0


        