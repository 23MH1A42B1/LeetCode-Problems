class Solution:
    def arrayChange(self, nums: list[int], op: list[list[int]]) -> list[int]:
        pos = {}

        for i, num in enumerate(nums):
            pos[num] = i

        for old, new in op:
            idx = pos[old]

            nums[idx] = new

            del pos[old]
            pos[new] = idx

        return nums
