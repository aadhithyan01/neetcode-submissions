class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if(len(nums) == 0):
            return 0
        snums = sorted(nums)

        count = 1
        maxcount = 1
        for i in range(1,len(nums)):
            if(snums[i]==snums[i-1]):
                continue
            elif(snums[i]-snums[i-1] == 1):
                count += 1
                maxcount = max(maxcount,count)   
            else:
                count=1
        print(maxcount)  
        return maxcount