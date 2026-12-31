class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            if flowerbed[i]==0:

                #check for the left pos
                if i == 0:
                    leftEmpty = True
                else:
                    leftEmpty = flowerbed[i-1]==0
                
                #check for right pos
                if i == len(flowerbed)-1:
                    rightEmpty = True
                else:
                    rightEmpty = flowerbed[i+1]==0
                
                if leftEmpty and rightEmpty :
                    flowerbed[i] = 1
                    n-=1
                
            if n<=0:
                return True
        
        return False
            



        