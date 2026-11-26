from collections import defaultdict

from main import SpaceComplexity, TimeComplexity

# n = len(strs), k = max word length

TIME_COMPLEXITY = TimeComplexity.LINEARITHMIC  # O(n*k * log k)
SPACE_COMPLEXITY = SpaceComplexity.LINEAR  # O(n*k)


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        group = defaultdict(list)
        for word in strs:
            sorted_word = "".join(sorted(word))
            group[sorted_word].append(word)

        return list(group.values())


if __name__ == "__main__":
    sol = Solution()
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    print(sol.groupAnagrams(strs))
