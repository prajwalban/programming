class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        h = {}

        for i in range(len(nums)):
            h[nums[i]] = i

        for old, new in operations:
            idx = h[old]
            nums[idx] = new

            h[new] = idx
            del h[old]

        return nums