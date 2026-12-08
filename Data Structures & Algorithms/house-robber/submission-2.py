class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return nums[0]
        x, y = nums[0], nums[1]
        # y is max attained if rob last house,
        # x is max attained if don't
        for n in nums[2:]:
            tmp = max(x+n, y) # either rob the new house, or don't
            x = max(y,x)
            y = tmp
        return(max(x,y))
