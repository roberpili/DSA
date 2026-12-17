from main import SpaceComplexity, TimeComplexity

TIME_COMPLEXITY = TimeComplexity.LINEAR
SPACE_COMPLEXITY = SpaceComplexity.LINEAR


class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        uniques = set(nums)
        global_count = 0

        for num in uniques:
            if num - 1 not in uniques:
                local = 0
                while num + local in uniques:
                    local += 1
                global_count = max(global_count, local)

        return global_count


if __name__ == "__main__":
    nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
    sol = Solution()
    print(sol.longestConsecutive(nums))
