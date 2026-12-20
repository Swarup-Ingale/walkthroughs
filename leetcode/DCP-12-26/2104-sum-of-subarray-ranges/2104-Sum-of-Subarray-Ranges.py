class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        total = 0

        stack: list[int] = []
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] >= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total -= nums[mid] * (mid - left) * (i - mid)
            stack.append(i)

        stack.clear()
        for i in range(n + 1):
            while stack and (i == n or nums[stack[-1]] <= nums[i]):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total += nums[mid] * (mid - left) * (i - mid)
            stack.append(i)

        return total