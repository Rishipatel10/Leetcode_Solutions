class Solution:
    def relativeSortArray(self, arr1: List[int], arr2: List[int]) -> List[int]:
        ans = []
        set1 = set()
        for i in arr2:
            for j in arr1:
                if i == j:
                    ans.append(i)
                    set1.add(i)
        arr1.sort()
        for i in arr1:
            if i not in set1:
                ans.append(i)
        return ans