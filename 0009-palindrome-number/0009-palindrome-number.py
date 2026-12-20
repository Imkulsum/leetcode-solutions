class Solution:
    def isPalindrome(self, x):
        # negatives are never palindromes; numbers ending in 0 can't be
        # palindromes either (unless the number is 0 itself)
        if x < 0 or (x % 10 == 0 and x != 0):
            return False

        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x //= 10

        # even length: x == reversed_half
        # odd length: the middle digit lands in reversed_half, so drop it with // 10
        return x == reversed_half or x == reversed_half // 10