class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        nums1.sort()
        nums2.sort()
        nums3=nums1+nums2
        nums3.sort()
        nums4=[]
        # print(nums3)
        j = 0
        for i in range(0,len(nums3)):
            if nums3[i]==0 and j<n:
                j=j+1
                continue
            else:
                nums4.append(nums3[i])
        for i in range(0,len(nums1)):
            nums1[i]=nums4[i]

        print(nums1)
s = Solution()
m=6
nums1 = [-1,0,0,3,3,3,0,0,0]

n=3
nums2 = [1,2,2]
s.merge(nums1,m,nums2,n)