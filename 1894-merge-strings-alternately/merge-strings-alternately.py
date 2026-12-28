class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        merged  = ''
        s1,s2 = 0,0 
        while s1 < len(word1) and s2 < len(word2):
            merged+=word1[s1]
            merged+=word2[s2]

            s1+=1
            s2+=1
        
        while s1< len(word1):
            merged+=word1[s1]
            s1+=1
        
        while s2< len(word2):
            merged+=word2[s2]
            s2+=1
        
        return merged
        

        #first add two strings alternately 
        #then add the remaining strings 
        #the core logic is you have to use two pointers and run the loop while the 
        #count of pointers is less than the length of the particular strings
        