class Solution:
    def reverseBits(self, n: int) -> int:
        if n == 0:
            return 0
        elif 0 <=n and n<=(2**31)-2 and n % 2 == 0:
            result = 0
            for _ in range(32):
                print("---------------------------------------")
                print(result,(n & 1))
                result <<= 1
                print(result,(n & 1))
                result |= (n & 1)
                print(result,(n & 1))
                n >>= 1
                print("---------------------------------------")
            return result



solution = Solution()
print(solution.reverseBits(43261596))

# 132010