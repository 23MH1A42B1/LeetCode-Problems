class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        windsum=sum(nums[:k])
        maxarr=windsum
        for i in range(k,len(nums)):
            windsum+=nums[i]
            windsum-=nums[i-k]
            maxarr=max(maxarr,windsum)
        return maxarr/k
        
    