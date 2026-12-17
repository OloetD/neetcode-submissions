class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def robI(arr):
            if not len(arr):
                return 0
            if len(arr) <= 2:
                return max(arr)
            x = 0
            y = 0
            for num in arr:
                tmp = x
                x = max(x,y)
                y = tmp + num
            return max(x,y)
        return max(robI(nums[1:]), robI(nums[:len(nums)-1]))