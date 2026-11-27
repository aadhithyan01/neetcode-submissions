class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict = {}
        for str in strs:
            sortstr = "".join(sorted(str))
            #print(str,sortstr)
            if sortstr not in dict:
                dict[sortstr] = [str]
            else:
                dict[sortstr] += [str]
        #print(dict)  
        res =[v for v in dict.values()]
            
        return res