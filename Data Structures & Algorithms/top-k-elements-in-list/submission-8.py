class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict1 = {}
        target = k
        for num in nums:
            if num not in dict1:
                dict1[num] = 1
            else:
                dict1[num] += 1
        #print(dict1)
        sortdict = dict(sorted(dict1.items(), key = lambda item:item[1], reverse = True))
        ls = [k for k,v in sortdict.items()]
        print(ls)    
        return ls[:k]
        