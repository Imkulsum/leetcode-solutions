class Solution:
    def reverse(self, x):
        sign = -1 if x < 0 else 1
        x = abs(x)

        # largest magnitude allowed: 2^31 - 1 for positives, 2^31 for negatives
        limit = 2147483647 if sign == 1 else 2147483648

        rev = 0
        while x:
            digit = x % 10
            x //= 10

            # would rev * 10 + digit exceed the limit? bail out before it happens
            if rev > limit // 10 or (rev == limit // 10 and digit > limit % 10):
                return 0

            rev = rev * 10 + digit

        return sign * rev