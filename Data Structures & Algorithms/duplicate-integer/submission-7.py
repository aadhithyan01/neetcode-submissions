class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        print(nums)
        dict = {}
        print(type(dict))
        for num in nums:
            if num not in dict:
                dict[num] = 1
            else:
                dict[num] =+ 1 
                return True   
        print(dict)
        return False
        