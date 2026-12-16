class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        dict1 = {}
        totalLength = len(nums)
        i=0
        while i<totalLength:
            if nums[i] not in dict1:
                dict1.update({nums[i]: 1})
            else:
                dict1.update({nums[i]: dict1[nums[i]]+1})
            i=i+1
        return min(dict1, key=dict1.get)



sol  = Solution()

print(sol.singleNumber([2,2,1]))