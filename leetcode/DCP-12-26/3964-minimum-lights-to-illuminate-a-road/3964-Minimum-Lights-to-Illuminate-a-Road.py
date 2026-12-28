class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                d[max(0, i - v)] += 1
                d[min(n, i + v + 1)] -= 1

        ans = 0
        cur = 0
        end = -1

        for i in range(n):
            cur += d[i]
            if cur == 0 and i > end:
                ans += 1
                end = i + 2

        return ans