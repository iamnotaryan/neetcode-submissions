class Solution:
    def waysToSplitArray(self, nums: List[int]) -> int:
        pass
        n = len(nums) 
        prefix = [0]*(n+1)
        for i in range(n):
            prefix[i+1]= prefix[i] + nums[i]

        split = 0
        for i in range(n-1):
            left = prefix[i+1]
            right = prefix[n] - prefix[i+1]
            if left >= right:
                split += 1
        return split