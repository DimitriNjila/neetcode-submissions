import re
class Solution:


    def isPalindrome(self, s: str) -> bool:



    
        combinedWordAlpha = re.sub(r'[^a-z0-9]', '', s.lower())
    
        print(combinedWordAlpha)
        print(combinedWordAlpha[::-1])
    

        return combinedWordAlpha == combinedWordAlpha[::-1]


        