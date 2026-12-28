
class Solution:
    def myPow(self, x, n):

        exponent = abs(n)
        result = 1.0

        while exponent > 0:
            if exponent % 2 == 1:
                result *= x

            x *= x
            exponent //= 2

        if n < 0:
            result = 1 / result

        return result
