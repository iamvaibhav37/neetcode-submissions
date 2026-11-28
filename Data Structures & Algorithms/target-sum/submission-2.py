class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = 0
        res = 0 
        offset = sum(nums)
        dp = [[-1]* 2*(offset+1) for _ in range(len(nums))]
        def solve(i,total):
            if i >= len(nums):
                if total == target:
                    return 1 
                else:
                    return 0  
            if dp[i][total] != -1:
                return dp[i][total]
            
            add = solve(i+1, total+nums[i])
            sub = solve(i+1, total-nums[i]) 
            dp[i][total] = add+sub 
            return add+sub
        return solve(0, 0)
        

