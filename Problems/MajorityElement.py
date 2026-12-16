class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        dict1 = {}
        totalLength = len(nums)
        i=0
        while i<totalLength:
            if nums[i] not in dict1:
                dict1.update({nums[i]: 1})
            else:
                dict1.update({nums[i]: dict1[nums[i]]+1})
            i=i+1
        return max(dict1, key=dict1.get)


        # return max(set(nums), key = nums.count)

sol = Solution()

print(sol.majorityElement([3,2,3]))