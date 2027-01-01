class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        numsSet1 = set(nums1)
        numsSet2 = set(nums2)

        res = []
        temp1 = []
        temp2 = []

        for num in numsSet1 :
            if num not in numsSet2:
                temp1.append(num)
        res.append(temp1)

        for num in numsSet2:
            if num not in numsSet1:
                temp2.append(num)
        res.append(temp2)

        return res


    


        


        
        

        