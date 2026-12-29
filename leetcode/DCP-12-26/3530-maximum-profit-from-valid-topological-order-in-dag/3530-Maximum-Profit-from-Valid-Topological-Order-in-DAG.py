class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        if not edges:
            return sum(i * s for i, s in enumerate(sorted(score), 1))

        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        full = (1 << n) - 1
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(full):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            rem = full ^ mask
            while rem:
                lsb = rem & -rem
                rem ^= lsb
                v = lsb.bit_length() - 1
                if (mask & pre[v]) == pre[v]:
                    nmask = mask | lsb
                    val = cur + pos * score[v]
                    if val > dp[nmask]:
                        dp[nmask] = val

        return dp[full]