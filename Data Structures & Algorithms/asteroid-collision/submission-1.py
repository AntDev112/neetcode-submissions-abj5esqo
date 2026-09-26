class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        stack = []
        for asteroid in asteroids:
            alive = True
            while alive and stack and asteroid < 0 and stack[-1] > 0:
                curr = stack[-1]
                if abs(curr) == abs (asteroid):
                    stack.pop()
                    alive = False
                elif abs(asteroid) < abs(curr):
                    alive = False
                else:
                    stack.pop()
            
            if alive:
                stack.append(asteroid)
        return stack

                

                


            

                        






