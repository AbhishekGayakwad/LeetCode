class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        shortest = min(strs, key=len)
        shortestLen = len(shortest)
        dict1 = {}
        k = shortestLen
        if len(strs) == 1:
            return strs[0]
        else:
            while k != -1:
                count = 0
                for i in strs:
                    if i[0:k] == shortest[0:k]:
                        count += 1
                        dict1[shortest[0:k]] = count
                    else:
                        continue
                k = k - 1

        if max(dict1.values()) > 1:
            return max(dict1, key=dict1.get)
        else:
            return ""


strs =  ["c"]
c = Solution()
print(c.longestCommonPrefix(strs))