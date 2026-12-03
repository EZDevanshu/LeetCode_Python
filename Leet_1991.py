class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        rightSum = 0
        total = sum(nums)


        for i in range(0 , len(nums)) :
            total -= nums[i]
            if i > 0 :
                rightSum += nums[i - 1]

            if rightSum == total :
                return i
        return -1