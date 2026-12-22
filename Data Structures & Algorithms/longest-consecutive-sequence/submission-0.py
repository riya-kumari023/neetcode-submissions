class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s = set(nums)
        ans = 0
        for i in s:
            if i-1 not in s:
                cu=i
                c=1
                while cu+1 in s:
                    c+=1
                    cu+=1
                ans= max(ans,c)
        return ans
                    




        