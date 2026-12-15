class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        print(nums,val)
        newlist=[]

        for j in range(0,len(nums)-1):
            if nums[j] == val:
                continue
            else:
                newlist.append(nums[j])

        return newlist






s= Solution()
nums=[3,2,2,3]
val=3
print(s.removeElement(nums,val))