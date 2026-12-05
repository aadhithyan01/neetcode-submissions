class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        if len(nums) == 1:
            return nums
        eledict = {}
        res = set()
        for i in range(len(nums)):
            print(nums[i])
            if nums[i] not in eledict:
                eledict[nums[i]] = 1
            else:
                eledict[nums[i]] += 1
            if eledict[nums[i]]>len(nums)/3:
                res.add(nums[i])
        print(eledict,len(nums)/3)
        return list(res)