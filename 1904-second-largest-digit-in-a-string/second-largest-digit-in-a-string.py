class Solution:
    def secondHighest(self, s: str) -> []:
        nums = []
        for ch in s:
            if ch.isdigit():
                nums.append(int(ch))
        
        arr = sorted(set(nums))
        n = len(arr)

        if len(arr)==0:
            return -1
        else:
            maxi = arr[n-1]
            secondMaxi = arr[n-2]

        if maxi != secondMaxi:
            return secondMaxi 
            
        return -1
        


        