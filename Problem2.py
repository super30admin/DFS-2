# Time Complexity : O(M) #M is the length of the decoded string
# Space Complexity : O(M)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Iterate through the given string and handle each char based on the below conditions.
#          2. If its a digit, start forming the number, if its an open bracket, then we store the formed string and the number outside the open bracket i.e., curr formed number.
#          3. When we find a closing bracket, we pop two values from the 


class Solution:
    def decodeString(self, s: str) -> str:
        res = []
        curr = 0
        stack = []


        for char in s:
            if char.isdigit():
                curr = curr * 10 + int(char)
            elif char == "[":
                stack.append((curr, res))
                res = []
                curr = 0
            elif char == "]":
                prevCurr, prevRes = stack.pop()
                prevRes.extend(res * prevCurr)
                res = prevRes
            else:
                res.append(char)
        return "".join(res)

