class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        n = len(candyType) // 2
        c = 0
        set1 = set()
        for i in candyType:
            if i not in set1:
                if c < n:
                    set1.add(i)
                    c += 1
        return len(set1)