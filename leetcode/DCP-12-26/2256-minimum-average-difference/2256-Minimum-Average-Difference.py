class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total_sum = sum(nums)
        left_sum = 0

        min_diff = float("inf")
        best_idx = 0

        for i in range(n):
            left_sum += nums[i]
            left_avg = left_sum // (i + 1)

            right_count = n - i - 1
            if right_count > 0:
                right_sum = total_sum - left_sum
                right_avg = right_sum // right_count
            else:
                right_avg = 0

            diff = abs(left_avg - right_avg)
            if diff < min_diff:
                min_diff = diff
                best_idx = i

        return best_idx