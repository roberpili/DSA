from main import SpaceComplexity, TimeComplexity

TIME_COMPLEXITY = TimeComplexity.LINEAR
SPACE_COMPLEXITY = SpaceComplexity.LINEAR


class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i in range(len(nums)):
            needed = target - nums[i]

            if needed in seen:
                return [seen[needed], i]
            seen[nums[i]] = i

        return []


if __name__ == "__main__":
    sol = Solution()
    nums = [3, 2, 4]
    target = 6
    print(sol.twoSum(nums, target))
