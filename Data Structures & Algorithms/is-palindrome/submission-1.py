class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_text = "".join(char.upper() for char in s if char.isalnum())
        if len(clean_text) == 0 or len(clean_text) == 1:
            return True
        else:
            
            #print(len(s),int(length/2),s[int(length/2)])
            
            print(clean_text)
            length = len(clean_text)
            for i in range(int(len(clean_text)/2)+1):          
                if clean_text[i] !=clean_text[length-i-1]:
                    return False
            return True