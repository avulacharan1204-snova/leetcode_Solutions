class Solution:
    def reverseWords(self, s: str) -> str:
        arrSplit = s.split()
        revWords = arrSplit[::-1]
        ans = " ".join(revWords)
        return ans
        