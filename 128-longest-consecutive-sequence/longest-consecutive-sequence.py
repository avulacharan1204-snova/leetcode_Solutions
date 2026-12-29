class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numsSet = set(nums)
        longestStreak = 0 

        for num in numsSet:
            if num-1 not in numsSet:
                currNum = num
                currStreak = 1

                while currNum + 1 in numsSet:
                    currNum +=1
                    currStreak +=1
                
                longestStreak = max(longestStreak,currStreak)
        
        return longestStreak

    
    # core logic is check for the starting point 
    # it is the number for which it's previous number won't exist 
    # and then keep on incrementing that number by 1 and also its streak by 1 as long as its successor exists 
    # maintain the longest Streak encountered so far 
    # set is used cause we can check for existence in o(1) tc
    
        