class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        arr = []

        for i, n in enumerate(nums):
            arr.append((n, i))

        arr.sort()

        l = 0
        r = len(arr) - 1

        while l < r:
            t = arr[l][0] + arr[r][0]

            if t == target:
                return sorted([arr[l][1], arr[r][1]])
            elif t < target:
                l += 1
            else:
                r -= 1