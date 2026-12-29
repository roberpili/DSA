from main import SpaceComplexity, TimeComplexity

TIME_COMPLEXITY = TimeComplexity.LINEAR
SPACE_COMPLEXITY = SpaceComplexity.CONSTANT


class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        l = 0
        r = len(numbers) - 1

        while l < r:
            cur = numbers[l] + numbers[r]
            if cur == target:
                return [l + 1, r + 1]
            elif cur > target:
                r -= 1
            else:
                l += 1

        return []


if __name__ == "__main__":
    numbers = [2, 7, 11, 15]
    target = 9
    sol = Solution()
    print(sol.twoSum(numbers, target))
