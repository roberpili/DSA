from main import SpaceComplexity, TimeComplexity

TIME_COMPLEXITY = TimeComplexity.LINEAR
SPACE_COMPLEXITY = SpaceComplexity.LINEAR


class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        hset = set()

        for num in nums:
            if num in hset:
                return True
            hset.add(num)

        return False


if __name__ == "__main__":
    sol = Solution()
    nums = [1, 2, 3, 1]
    print(sol.containsDuplicate(nums))
