class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        B = 100_000
        s = sorted(nums)

        candidates = [
            s[n - 1] * s[n - 2] * s[n - 3],
            s[0] * s[1] * s[n - 1],
            s[n - 1] * s[n - 2] * B,
            s[0] * s[1] * B,
            (-s[0]) * s[n - 1] * B,
        ]

        return max(candidates)