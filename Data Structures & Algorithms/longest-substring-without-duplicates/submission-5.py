class Solution:  
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        substr =[]
        max_len = 0
        while right < len(s):
            #print(right,s[right],substr)
            if s[right] not in substr:
                substr = s[left:right+1]
            else:
                while s[right] in substr:
                    left += 1
                    substr = s[left:right]
            substr = s[left:right+1]
            max_len = max(max_len, right - left + 1)
            right +=1
            #print(substr,max_len)
        return max_len 

