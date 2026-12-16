class Solution:
    def reverse(self, x: int) -> int:
        INT_MAX = 2147483647
        INT_MIN = -2147483648
        rev = 0
        while x != 0:
            digit = int(math.fmod(x, 10))
            x = int(x / 10)

            if rev < INT_MAX // 10 or (rev == INT_MAX // 10 and digit > 7):
                return 0

            if rev > int(INT_MIN / 10) or (rev == int(INT_MIN / 10) and digit < -8):
                return 0

            rev = rev * 10 + digit

        return rev



sol = Solution()
print(sol.reverse(-321))

