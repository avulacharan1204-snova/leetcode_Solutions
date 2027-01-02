class Solution:
    def secondHighest(self, s: str) -> []:
        nums = []
        for ch in s:
            if ch.isdigit():
                nums.append(int(ch))
            
        if len(nums) == 0:
            return -1
        else:
            maxi = -1
            secondMaxi = -1

            for i in range(len(nums)):
                if nums[i]>maxi:
                    secondMaxi = maxi
                    maxi = nums[i]
                elif nums[i]>secondMaxi and nums[i]<maxi:
                    secondMaxi = nums[i]
            
        
        return secondMaxi


            
        


        