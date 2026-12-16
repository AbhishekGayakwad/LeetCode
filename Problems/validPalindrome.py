from operator import truediv


class Solution:
    def isPalindrome(self, s: str) -> bool:
        reverseOnlyAlphaNumeric = ""
        for char in s:
            if char.isalnum():
                reverseOnlyAlphaNumeric = reverseOnlyAlphaNumeric + char

        if reverseOnlyAlphaNumeric.lower() == reverseOnlyAlphaNumeric[::-1].lower():
            return True
        else:
            return False





sol = Solution()
print(sol.isPalindrome('A man, a plan, a canal: Panama'))
