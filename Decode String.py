#Problem 2

# Initialize an empty stack.
# Iterate through each character in the string:
#   If the character is not ], push it onto the stack.
#   If it is ]:
#       Pop characters until [ is found to build the substring.
#       Pop [ from the stack.
#       Pop all consecutive digits to form the repeat count k.
#       Repeat the substring k times and push the result back onto the stack.
# After processing all characters, join the stack contents to form the final decoded string.

#T: O(nN), There are O(n) stack pushes and pops because each closing bracket pushes one decoded block, not its individual characters. 
# Prepending a popped block or expanding a bracket can copy up to O(N) characters. This accounts for both repeated front concatenation and copying the same decoded block through nested brackets.

#S: O(n+N), Where n is the length of the input string and N is the length of the output string.

class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        for i in range(len(s)):
            if s[i] != "]":
                stack.append(s[i])
            else:
                sub_s = ""
                while stack[-1] != "[":
                    sub_s = stack.pop() + sub_s
                stack.pop()

                k = ""
                while stack and stack[-1].isdigit():
                    k = stack.pop() + k
                stack.append(int(k) * sub_s)

        return "".join(stack)