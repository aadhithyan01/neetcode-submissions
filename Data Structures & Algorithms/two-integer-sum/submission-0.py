class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # a = 0
        # b = 1
        for i in range(0,len(nums)):
            for j in range(i+1,len(nums)):
                # print(i,j,nums[i],nums[j])
                if(nums[i]+nums[j]==target):
                    print(i,j)
                    return [i, j]