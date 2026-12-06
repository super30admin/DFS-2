class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        current_num = 0
        current_string = ""

        for char in s:
            if char.isdigit():
                current_num = current_num * 10 + int(char)

            elif char == "[":
                stack.append((current_string, current_num))
                current_string = ""
                current_num = 0

            elif char == "]":
                previous_string, repeat = stack.pop()
                current_string = previous_string + current_string * repeat

            else:
                current_string += char

        return current_string

# Time Complexity: O(n + k), where k is the length of the decoded string
# Space Complexity: O(n + k)