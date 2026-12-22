class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        f=Counter(nums)
        a=[]
        ans=[]
        for i  in f:
            a.append((f[i],i))
        a.sort(reverse=True)
        for i in range(k):
            ans.append(a[i][1])
        
        return ans

        