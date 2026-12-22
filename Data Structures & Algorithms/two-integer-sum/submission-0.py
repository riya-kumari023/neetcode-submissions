class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash={}
        for i,n in enumerate(nums):
            c=target-n
            if c in hash:
                return [hash[c],i]
            hash[n]=i
