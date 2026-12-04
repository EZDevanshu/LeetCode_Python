class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curMax , curMin =  1, 1
        res = max(nums)

        for n in nums :
            temp = curMax * n
            curMax = max(temp, curMin * n , n)
            curMin = min(curMin * n ,temp, n)

            res = max(res , curMax)
        
        return res
