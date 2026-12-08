class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        helper = {}
        for i, num in enumerate(nums):
            curr_t = target - num
            if curr_t in helper:
                return [helper[curr_t], i]
            helper[num] = i
        
        return []