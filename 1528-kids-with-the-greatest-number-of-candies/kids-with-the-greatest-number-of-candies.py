class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res = [1]*len(candies)
        maxCandie = max(candies)
        for i in range(len(candies)):
            currCandie = candies[i]+extraCandies
            if currCandie >= maxCandie:
                res[i]= True
            else:
                res[i] = False
        
        return res
            

        