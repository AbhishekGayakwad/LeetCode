class Solution:
    def reverseBits(self, n: int) -> int:
        if n == 0:
            return 0
        elif 0 <=n and n<=(2**31)-2 and n % 2 == 0:
            quotient=n
            binarynumber=''
            while quotient > 0:
                rem = quotient%2
                quotient = quotient // 2
                binarynumber=str(rem)+binarynumber
            binarynumberlen = len(str(binarynumber))
            r = 32 - binarynumberlen
            thitytwobit = ""
            while r > 0:
                thitytwobit = thitytwobit+str(0)
                r-=1
            reveserbinary = (thitytwobit+binarynumber)[::-1]
            reveserbinarylength = len(reveserbinary)-1
            decimalval1 = 0
            index=0
            while(reveserbinarylength >= 0):

                decimalval=int(reveserbinary[index])*(2**reveserbinarylength)
                decimalval1 = decimalval1+decimalval
                reveserbinarylength-=1
                index+=1
            return decimalval1



solution = Solution()
print(solution.reverseBits(43261596))

# 132010