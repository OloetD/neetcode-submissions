class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not len(nums):
            return 0
        lens = {}
        res = 0
        for num in nums:
            if num in lens:
                continue
            l = 1
            if num-1 in lens:
                l+= lens[num-1]
            if num+1 in lens:
                l+= lens[num+1]
            lens[num] = l
            if num-1 in lens:
                lens[num-lens[num-1]] = l
            if num+1 in lens:
                lens[num+lens[num+1]] = l
            res = max(res, l)
        return res
            
        
