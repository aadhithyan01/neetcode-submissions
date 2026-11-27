class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        num_count1 = {}
        num_count2 = {}
        l = len(s)
        l2 = len(t)
        if(l!=l2):
            return False
        # print(l)
        for i in range(l):
            if s[i] in num_count1:
                num_count1[s[i]] += 1
                # return true
            else:
                num_count1[s[i]] = 1
            if t[i] in num_count2:
                num_count2[t[i]] += 1
                # return true
            else:
                num_count2[t[i]] = 1
        # print(num_count1,num_count2)
        return(num_count1==num_count2)