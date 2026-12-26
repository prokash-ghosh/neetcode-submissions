class MedianFinder:

    def __init__(self):
        self.nums = []

    def addNum(self, num: int) -> None:
        return self.nums.append(num)        

    def findMedian(self) -> float:
        self.nums = sorted(self.nums)
        n = len(self.nums)
        if n % 2 == 0:
            mid = (self.nums[n//2]+ self.nums[(n//2)-1])/2
        else:
            mid = self.nums[(n-1)//2]
        return mid

        