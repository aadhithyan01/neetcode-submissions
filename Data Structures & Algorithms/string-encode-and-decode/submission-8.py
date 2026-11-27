class Solution:

    def encode(self, strs: List[str]) -> str:
        #print(strs)
        summa = "#".join(strs)
        ls = ""
        for se in strs:
            #print(se,len(se)) 
            ls += f"{len(se)}#{se}"
        #print(ls)    
        return ls

    def decode(self, s: str) -> List[str]:
        print(s,len(s))
        mainls = []
        i = 0
        while i < len(s):
            #print(i)
            print(s[i])
            num_str = ''
            while s[i] != '#':
                num_str += s[i]
                i+=1
            print("numstr:", num_str)
            length = int(num_str)
            i+=1
            word_str = ''
            for j in range(i,i+length):
                word_str += s[j]
            print("word_str:", word_str)
            mainls += [word_str]
            i += length
        return mainls