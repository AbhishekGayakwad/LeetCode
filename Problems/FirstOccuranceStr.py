class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        index = -1
        for i in range(0,len(haystack)):

            forward = len(needle)
            if haystack[i:forward+i] == needle:
                print(haystack[i:forward + i])
                index=i
                break

        return index


c=Solution()
haystack="sadbutsad"
needle="sad"
print(c.strStr(haystack,needle))