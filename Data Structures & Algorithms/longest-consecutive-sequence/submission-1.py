class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = sorted(nums)
        if len(nums)==0:
            return 0
        count = 0
        lastsmall = float('-inf')
        longest = 1
        for i in range(len(nums)):
            if nums[i]-1 == lastsmall:
                count += 1
                lastsmall = nums[i]
            elif nums[i] != lastsmall:
                count = 1
                lastsmall = nums[i]
            longest = max(longest , count)
        return longest
