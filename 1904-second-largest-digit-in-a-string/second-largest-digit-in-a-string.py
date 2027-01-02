class Solution:
    def secondHighest(self, s: str) -> int:
        maxi = -1
        secondMaxi = -1

        for ch in s:
            if ch.isdigit():
                num = int(ch)

                if num>maxi:
                    secondMaxi = maxi
                    maxi = num
                elif num>secondMaxi and num<maxi:
                    secondMaxi = num
        
        return secondMaxi


            
        


        