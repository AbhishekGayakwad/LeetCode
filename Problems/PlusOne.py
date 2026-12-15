class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        str1=''
        for i in range(len(digits)):
            str1=str1+str(digits[i])
        num = int(str1)+1
        listnum = [int(d) for d in str(num)]
        return listnum



c = Solution()
print(c.plusOne([1,2,3]))

