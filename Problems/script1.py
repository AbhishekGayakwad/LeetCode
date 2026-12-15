class Solution:
    def romanToInt(self, s: str) -> int:
        temp = 0
        right = 0
        dict = {
            "I":1,
            "V":5,
            "X":10,
            "L":50,
            "C":100,
            "D":500,
            "M":1000
        }
        while right<len(s):
            if right+1 < len(s) and dict[s[right+1]]>dict[s[right]]:
                temp= temp+dict[s[right+1]]-dict[s[right]]
                right = right + 2
            else:
                temp = temp + dict[s[right]]
                right = right + 1


        return temp
c = Solution()
print(c.romanToInt("III"))

