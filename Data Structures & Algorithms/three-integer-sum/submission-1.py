class Solution:
    def twosum(self,target,nums,i,j):

        result = []
        while i < j:
            if nums[i]+nums[j] > target:
                j -= 1
            elif nums[i]+nums[j] < target:
                i += 1
            else:
                while ( i < j and nums[i]==nums[i+1]):
                    i+=1
                while ( i < j and nums[j]==nums[j-1]):
                    j-=1
                result.append([-target,nums[i],nums[j]])
                i+=1
                j-=1
        return result

    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = []
        if len(nums)<3:
            return []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i-1]:#check duplicates for n1
                continue
            n1 = nums[i]
            target = -n1
            result += self.twosum(target,nums,i+1,len(nums)-1)#find the remaining two elements
        return result