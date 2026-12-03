class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n=len(nums)
        ans=[0]*(n*2)

        t=len(ans)
        for i in range (n):
            if t>=n:
                ans[i],ans[t-1]=nums[i],nums[n-1-i]
                t-=1
        return ans