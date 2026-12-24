class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result={}
        for index, item in enumerate(nums):
            needed = target - item

            # Check whether needed exists
            if needed in result:
                return [result[needed],index]
            # If not, store item and its index
            else:
                result[item]=index