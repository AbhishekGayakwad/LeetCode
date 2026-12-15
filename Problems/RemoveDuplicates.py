from multiprocessing.reduction import duplicate


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        i = 1

        for j in range(1,len(nums)):
            if nums[j] == nums[i-1]:
                print("duplicate")
            else:
                nums[i]=nums[j]
                i=i+1
        return i





nums=[0,0,1,1,1,2,2,3,3,4]
s = Solution()
print(s.removeDuplicates(nums))