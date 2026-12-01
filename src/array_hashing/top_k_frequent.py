from collections import Counter
from heapq import heappop, heappush

from main import SpaceComplexity, TimeComplexity

# where n: number of elements. m: the unique elements
TIME_COMPLEXITY = TimeComplexity.LINEARITHMIC  # o(n+logm)
SPACE_COMPLEXITY = SpaceComplexity.LINEAR


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        h = []
        ccs = Counter(nums)

        for n, r in ccs.items():
            heappush(h, (-r, n))

        res = []
        while len(res) != k:
            r, n = heappop(h)
            res.append(n)

        return res


if __name__ == "__main__":
    sol = Solution()
    nums = [1, 1, 1, 2, 2, 3]
    k = 2

    print(sol.topKFrequent(nums, k))
