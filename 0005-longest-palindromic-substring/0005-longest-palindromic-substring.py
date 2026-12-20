class Solution:
    def longestPalindrome(self, s):
        start, best_len = 0, 1

        def expand(left, right):
            # grow outward while the characters match
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            # after the loop, the palindrome is s[left+1 : right]
            return left + 1, right - left - 1

        for i in range(len(s)):
            # odd-length palindrome centered at i
            l1, len1 = expand(i, i)
            # even-length palindrome centered between i and i+1
            l2, len2 = expand(i, i + 1)

            if len1 > best_len:
                start, best_len = l1, len1
            if len2 > best_len:
                start, best_len = l2, len2

        return s[start:start + best_len]