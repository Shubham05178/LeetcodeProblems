class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        c=0
        for i in range(n-1):
            maxi=nums[i]
            mini=nums[i]
            for j in range(i+1,n):
                maxi=max(maxi,nums[j])
                mini=min(mini,nums[j])
                c+=(maxi-mini)
        return c


        
