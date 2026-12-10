class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # for i in range(0,len(nums)-1):
        #     for j in range(i+1,len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return i,j
                    
        # return 0
        freq = {}
        for i in range(len(nums)):
            res = target - nums[i]
            if res in freq:
                return [freq[res],i]
            freq[nums[i]] = i