class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        left , right = 0 ,0

        while right<=len(nums)-1:
            if nums[right]!=0:
                nums[left]=nums[right]
                left+=1
            right+=1
        for i in range(left,len(nums)):
            nums[i]=0
        
        return nums