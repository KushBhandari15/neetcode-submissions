class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        res = nums[0]
        l, r = 0, len(nums) -1
        while l < r:
            mid = (l + r) // 2
            print(nums[mid])
            res = min(res, nums[mid], nums[l], nums[r])
            if nums[l] < nums[mid]:
                l = mid + 1
            else:
                r = mid - 1
        
        return res
            