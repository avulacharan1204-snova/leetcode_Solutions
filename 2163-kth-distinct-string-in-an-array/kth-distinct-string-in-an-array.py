class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        Dict = {}
        for ch in arr:
            Dict[ch] = Dict.get(ch,0)+1

        res = []
        for i in range(len(arr)):
            if Dict[arr[i]]==1:
                res.append(arr[i])

        if k>len(res):
            return ""
        else:
            return res[k-1]

        