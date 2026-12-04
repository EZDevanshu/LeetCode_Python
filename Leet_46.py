class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result = []

        def backtrack(templist) :
            if len(templist) == len(nums) :
                result.append(templist.copy())
                return 
            for number in nums :

                if number in templist :
                    continue
                
                templist.append(number)

                backtrack(templist)

                templist.pop()
        backtrack([])
        return result