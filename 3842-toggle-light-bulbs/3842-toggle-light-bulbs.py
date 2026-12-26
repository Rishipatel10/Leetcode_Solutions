class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = []
        for i in bulbs:
            if i not in ans:
                ans.append(i)
            elif i in ans:
                ans.remove(i)
        return sorted(ans)