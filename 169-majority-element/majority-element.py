class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        Map = {}
        n = len(nums)

        for num in nums:
            Map[num] = Map.get(num,0)+1
        
        for num in nums:
            if Map[num] > n/2:
                return num
    
        