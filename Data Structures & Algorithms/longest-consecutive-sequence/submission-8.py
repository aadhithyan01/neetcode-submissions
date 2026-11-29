class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #print(nums)
        if len(nums) == 0: 
            return 0
        num_set =set(nums)
        if len(num_set) == 1: 
            return 1
        longest = 0
        for i in num_set:
            if (i-1) in num_set:
                continue
            elif (i-1) not in num_set:
                #print(i)
                count = 1
                while (i+1) in num_set:
                    i+=1
                    count+=1
                longest = max(longest,count)
                #print(longest)
        return longest