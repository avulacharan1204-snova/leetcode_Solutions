class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        Dict = {}
        occurences = []

        for num in arr:
            Dict[num] = Dict.get(num,0)+1
        
        for value in Dict.values():
            occurences.append(value)
        
        return len(occurences)==len(set(occurences))

        
        

        