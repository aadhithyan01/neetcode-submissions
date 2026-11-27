class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_dict = {}
        for num in nums:
            print(num)
            if num in num_dict:
                num_dict[num]+=1
            else:
                num_dict[num]=1
        print(num_dict)
        res = []
        j = 0
        sorted_keys = sorted(num_dict, key=num_dict.get, reverse=True)
        for val in sorted_keys:
            if j < k:
                j +=1
                res.append(val)
            else:
                return res
        return res

        