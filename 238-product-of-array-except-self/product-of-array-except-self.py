class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        res = [1]*len(nums)
        prefix = 1
        suffix = 1

        for i in range(len(nums)):
            res[i]=prefix
            prefix*=nums[i]
        
        for i in range(len(nums)-1,-1,-1):
            res[i]*=suffix
            suffix*=nums[i]

        return res


# just traverse from left to right and calculate the prefix array
# then traverse from right to left now calculate suffix array along with prefix and suffix resultant product
#return resultant product array



        

        