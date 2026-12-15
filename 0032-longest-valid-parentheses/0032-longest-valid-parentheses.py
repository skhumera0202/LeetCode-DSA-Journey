class Solution(object):
    def longestValidParentheses(self, s):
        n=len(s)
        dp=[0] * n
        max_len=0
        for i in range(1,n):
            if s[i] == ')':
                if s[i - 1] == '(':
                    dp[i]=2+(dp[i-2] if i >= 2 else 0)
                elif s[i - 1] == ')':
                    prev=i - dp[i - 1] - 1
                    if prev >= 0 and s[prev] == '(':
                        dp[i]=dp[i - 1] + 2
                        if prev > 0:
                            dp[i] +=dp[prev - 1]
                max_len=max(max_len, dp[i])
        return max_len
        """
        :type s: str
        :rtype: int
        """
        