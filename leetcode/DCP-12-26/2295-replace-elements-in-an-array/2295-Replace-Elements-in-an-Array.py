class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos: dict[int, int] = {val: idx for idx, val in enumerate(nums)}

        for old_val, new_val in operations:
            idx = pos.pop(old_val)
            nums[idx] = new_val
            pos[new_val] = idx

        return nums