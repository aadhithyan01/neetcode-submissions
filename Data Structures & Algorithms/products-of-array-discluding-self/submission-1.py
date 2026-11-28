class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #print(nums)
        prefix = [1] * len(nums)
        #print(prefix)
        suffix = [1] * len(nums)
        #print(suffix)
        for i in range(1,len(nums)):
            #print(i,nums[i])
            prefix[i] = nums[i-1]*prefix[i-1]
            #print(len(nums)-i-1,nums[len(nums)-i-1])
            suffix[len(nums)-i-1] = nums[len(nums)-i]*suffix[len(nums)-i]
        res = [1]*len(nums)
        for i in range(len(nums)):
            res[i] = prefix[i]*suffix[i]
        #print(prefix)
        #print(suffix)    
        #print(res)    
        return res