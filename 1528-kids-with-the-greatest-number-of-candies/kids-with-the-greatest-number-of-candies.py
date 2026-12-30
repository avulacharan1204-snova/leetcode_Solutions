class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        res = []
        maxCandie = max(candies)
        for i in range(len(candies)):
            res.append(candies[i]+extraCandies >= maxCandie)
        
        return res
            

        