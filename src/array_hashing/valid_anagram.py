from main import SpaceComplexity, TimeComplexity

TIME_COMPLEXITY = TimeComplexity.LINEAR
SPACE_COMPLEXITY = SpaceComplexity.LINEAR


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_map = {}
        t_map = {}

        for c in s:
            s_map[c] = s_map.get(c, 0) + 1
        for c in t:
            t_map[c] = t_map.get(c, 0) + 1

        return s_map == t_map


if __name__ == "__main__":
    sol = Solution()
    s = "anagram"
    t = "nagaram"
    print(sol.isAnagram(s, t))
