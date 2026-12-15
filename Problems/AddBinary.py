class Solution:
    def addBinary(self, a: str, b: str) -> str:
        if int(a)==0 and int(b)==0:
            return "0"
        intA=0
        intB=0
        for i in range(0,len(str(a))):
            # print(a[i])
            intA += int(a[i]) * (2 ** ((len(str(a))-1)-i))
        # for p, digit in enumerate(str(b)[::-1]):
        #     intB += int(digit) * (2 ** p)
        for j in range(0,len(str(b))):
            # print(b[j])
            intB += int(b[j]) * (2 ** ((len(str(b))-1)-j))

        sumAB = intA+intB
        # print(sumAB)
        binary=''
        while  (sumAB>0):
            binary = str(sumAB % 2)+binary
            sumAB //= 2
        return binary

c=Solution()
print(c.addBinary('1010','1011'))