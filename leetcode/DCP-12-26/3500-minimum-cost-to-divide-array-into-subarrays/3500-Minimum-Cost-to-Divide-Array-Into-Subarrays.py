class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)

        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for idx in range(n):
            pref_nums[idx + 1] = pref_nums[idx] + nums[idx]
            pref_cost[idx + 1] = pref_cost[idx] + cost[idx]

        total_cost = pref_cost[n]
        dp = [0] * (n + 1)

        for r in range(1, n + 1):
            slope = pref_nums[r] + k
            best = dp[0] - slope * pref_cost[0]
            for l in range(1, r):
                cand = dp[l] - slope * pref_cost[l]
                if cand < best:
                    best = cand
            dp[r] = best + pref_nums[r] * pref_cost[r] + k * total_cost

        return dp[n]