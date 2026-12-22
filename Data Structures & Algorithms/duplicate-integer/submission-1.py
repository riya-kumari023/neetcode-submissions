class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        h=set()
        for i in nums:
            h.add(i)
        if len(h)==len(nums):
            return False
        else:
            return True
        