class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        s = s.lower()
        s = re.sub(r'[^a-zA-Z0-9]', '', s)
        right = len(s) - 1

        while left <= right:
            if s[left] != s[right]:
                return False

            left += 1
            right -= 1

        return True
