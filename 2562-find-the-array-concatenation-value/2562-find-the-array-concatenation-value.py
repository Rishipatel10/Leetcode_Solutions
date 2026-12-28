class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        ans = []
        l = 0
        r = len(nums) - 1
        while l <= r:
            if l == r:
                ans .append(nums[l])
                break
            c = str(nums[l]) + str(nums[r])
            ans.append(int(c))
            l += 1
            r -= 1
        return sum(ans)