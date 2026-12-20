from main import SpaceComplexity, TimeComplexity

TIME_COMPLEXITY = TimeComplexity.LINEAR
SPACE_COMPLEXITY = SpaceComplexity.LINEAR


class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = "".join(s.split()).lower()
        s = "".join(c for c in s if c.isalnum())

        l = 0
        r = len(s) - 1
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1

        return True


if __name__ == "__main__":
    sol = Solution()
    s = " "
    print(sol.isPalindrome(s))
