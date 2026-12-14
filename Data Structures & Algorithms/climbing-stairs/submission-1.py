class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        previousTwo = 1
        previousOne = 2

        for i in range(3, n + 1):
            current = previousOne + previousTwo
            previousTwo = previousOne
            previousOne = current
        
        return previousOne