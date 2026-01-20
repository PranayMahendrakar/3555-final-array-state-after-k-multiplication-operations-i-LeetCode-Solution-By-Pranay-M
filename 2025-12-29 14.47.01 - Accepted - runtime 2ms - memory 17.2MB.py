class Solution:
    def getFinalState(self, nums: List[int], k: int, multiplier: int) -> List[int]:
        for _ in range(k):
            # Find the minimum value and its first occurrence index
            min_val = min(nums)
            min_idx = nums.index(min_val)
            # Multiply it
            nums[min_idx] *= multiplier
        return nums