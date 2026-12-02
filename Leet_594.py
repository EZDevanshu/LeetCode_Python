class Solution:
    def findLHS(self, nums: list[int]) -> int:
        nums.sort()

        if len(nums) < 2 :
            return 0
        
        l = 0 
        r = 1
        maxLen = 0

        for r in range(len(nums)) :
            while nums[r] - nums[l] > 1 :
                l += 1
            if nums[r] - nums[l] == 1 :
                maxLen = max(maxLen , r - l + 1)

        return maxLen