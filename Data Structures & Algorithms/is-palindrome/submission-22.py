class Solution:
    # non alphabetic values, spaces, capitalization
    def isPalindrome(self, s: str) -> bool:
        
        L, R = 0, len(s)-1

        if not s:
            return True
        
        while L<R:

            while L<R and not s[L].isalnum():
                L+=1
            
            while L<R and not s[R].isalnum():
                R-=1

            if s[L].lower() == s[R].lower():
                L+=1
                R-=1
                continue
            
            else:
                return False

        return True

