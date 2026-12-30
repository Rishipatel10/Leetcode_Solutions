class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}
        for i in range(len(arr)):
            if arr[i] in freq:
                freq[arr[i]] +=1
            else:
                freq[arr[i]] =1
        count = 0
        for n , c in freq.items():
            if c == 1:
                count += 1
                if count == k:
                    return n
        return "" 