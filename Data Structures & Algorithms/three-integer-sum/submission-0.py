class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}
        res = []
        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in dict:
                A= tuple(sorted([-target,nums[dict[diff]],nums[i]]))
                res.append(A)
            dict[nums[i]] = i
        return res
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = set()
        for i in range(0,len(nums)):
            triplets = self.twoSum(nums[:i]+nums[i+1:],-nums[i])
            #print(i,nums[i],nums[:i]+nums[i+1:])
            for t in triplets:
                res.add(t)
        return [list(t) for t in res]