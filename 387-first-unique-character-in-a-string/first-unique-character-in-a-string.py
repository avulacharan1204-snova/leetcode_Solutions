class Solution:
    def firstUniqChar(self, s: str) -> int:
        sMap = {}
        for ch in s:
            sMap[ch] = sMap.get(ch,0)+1
        
        for i in range(len(s)):
            if sMap[s[i]]==1:
                return i
        return -1