class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        mapping = {')': '(', '}': '{', ']': '['}

        for char in s:
            print(f"Reading: {char}")
            if char in mapping:  # Closing bracket
                top_element = stack.pop() if stack else '#'
                print(f"  Popped: {top_element}, Stack now: {stack}")
                if mapping[char] != top_element:
                    print("  ❌ Mismatch found!")
                    return False
            else:  # Opening bracket 
                stack.append(char)
                print(f"  Pushed: {char}, Stack now: {stack}")

        print(f"Final Stack: {stack}")
        return not stack

a = Solution()
print(a.isValid("<((){}[])"))