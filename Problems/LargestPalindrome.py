class Solution:
    def longestPalindrome(self, s: str) -> str:
        string1=s
        listString={}
        for j in range(len(string1),0,-1):
            for i in range(0,j):
                # print(string1[i:j])
                if self.isPalindrome(string1[i:j]):
                    listString.update({string1[i:j]:len(string1[i:j])})
        # print(listString)
        return max(listString,key=listString.get)
        # listString.max
    def isPalindrome(self, s: str) -> bool:
        # print(s[::-1])
        if s==s[::-1]:
            return True
        else:
            return False



sol =   Solution()
s= "cbbd"
print(sol.longestPalindrome(s))