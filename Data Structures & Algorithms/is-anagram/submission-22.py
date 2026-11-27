class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #print(s)
        #print(t)
        if(len(s)!=len(t)):
            return False
        dict1 = {}
        dict2 = {}    
        for i in range(len(s)):
            #print(s[i])
            if s[i] not in dict1:
                dict1[s[i]] = 1
            else:
                dict1[s[i]] += 1
            if t[i] not in dict2:
                dict2[t[i]] = 1
            else:
                dict2[t[i]] += 1    
            #print(t[i])  
        print(dict1)
        print(dict2)
        print(dict1 == dict2)
        return (dict1 == dict2)
        