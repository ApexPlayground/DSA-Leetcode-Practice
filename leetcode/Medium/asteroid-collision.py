// Problem: Asteroid Collision
// Platform: leetcode
// Rating/Difficulty: Medium
// Language: python3
// Verdict: Accepted
// URL: https://leetcode.com/problems/asteroid-collision/
// Solved on: 2026-12-30T07:41:21.563Z

class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        

        for asteroid in asteroids:
            is_destroyed = False

            if asteroid < 0:

                if stack and stack[-1] < 0:
                    stack.append(asteroid)
                    continue # next iteration of the for loop
                

                while stack and stack[-1] > 0 and abs(asteroid) >= stack[-1]:
                    if abs(asteroid) == stack[-1]:
                        stack.pop()
                        is_destroyed = True
                        break # breaks out of the while loop 
            
                    stack.pop()
                
                if stack and abs(asteroid) < stack[-1]:
                    is_destroyed = True
                
            if not is_destroyed:
                stack.append(asteroid)
        
        return stack
            
                
                


                    


            # while stack and asteriod < 0:

            #     #  astroid is going left so just break while loop 
            #     if stack[-1] < 0:
            #         break
                
            #     if abs(asteriod) > stack[-1]:
            #         stack.pop()
            #     elif stack[-1] > abs(asteriod):
            #         continue
            #     else:
            #         stack.pop()
                

            # stack.append(asteriod)

        
        