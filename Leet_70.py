class Solution:
    def climbStairs(self, n: int) -> int:
        
        def uperjavucheee(n) :
            if n == 1 :
                return 1 
            if n == 2 :
                return 2 

            return uperjavucheee(n - 1) + uperjavucheee(n - 2)

        return uperjavucheee(n)
