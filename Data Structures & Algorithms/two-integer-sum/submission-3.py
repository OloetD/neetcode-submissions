class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        differences = {}
        for i, n in enumerate(nums):
            if n in differences: 
                return [differences.get(n),i]
            diff = target - n
            differences[diff] = i  # Keep a growing set of indices


