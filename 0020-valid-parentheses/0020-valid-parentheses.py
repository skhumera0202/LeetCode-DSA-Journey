class Solution(object):
    def isValid(self, s):
        stack=[]
        pairs={
            ")":"(",
            "}":"{",
            "]":"["
        }
        for char in s:
            if char in "({[":
                stack.append(char)
            else:
                if not stack:
                    return False
                if stack[-1] !=pairs[char]:
                    return False
                stack.pop()
        return len(stack) == 0


        """
        :type s: str
        :rtype: bool
        """
        