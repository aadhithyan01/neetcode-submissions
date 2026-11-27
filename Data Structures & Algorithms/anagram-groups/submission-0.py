class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram_dict = defaultdict(list) 
        print(anagram_dict)
       
        for str in strs:
            num_count = [0]*26
            # num_count = {}
            for i in str:
                print(i)
                num_count[ord(i)-ord('a')]+=1
            print(str)    
            print(num_count)
            key = tuple(num_count)
            anagram_dict[key].append(str)
            print("\n")

        print(anagram_dict)
        return(anagram_dict.values())