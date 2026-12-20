class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        uni = []
        for i in nums:
            if i not in uni:
                uni.append(i)
        uni = sorted(uni)
        nums =sorted(nums)
        if uni != nums:
            return True
        else:
            return False
        