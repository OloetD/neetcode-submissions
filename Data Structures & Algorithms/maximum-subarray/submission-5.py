class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur, max_ = nums[0], nums[0]
        for i in range(1, len(nums)):
            x = nums[i]
            if x > cur and cur < 0:
                cur = x
                if cur > max_:
                    max_ = cur
                continue
            cur = cur+x
            if cur > max_:
                max_ = cur
            # print(cur, max_)
        return max_
            