from operator import truediv


class Solution:
    def isPalindrome(self, s: str) -> bool:
        totalLength = len(s)-1
        reverseOnlyAlphaNumeric = ""
        while totalLength<0:
            if s[totalLength].isalnum():
                reverseOnlyAlphaNumeric=reverseOnlyAlphaNumeric+s[totalLength]
            totalLength-=1
        if reverseOnlyAlphaNumeric.lower() == reverseOnlyAlphaNumeric[::-1].lower():
            return True
        else:
            return False





sol = Solution()
print(sol.isPalindrome('A man, a plan, a canal: Panama'))
