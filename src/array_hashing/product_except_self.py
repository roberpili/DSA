from main import SpaceComplexity, TimeComplexity

TIME_COMPLEXITY = TimeComplexity.LINEAR
SPACE_COMPLEXITY = SpaceComplexity.LINEAR


class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        pre = [1] * len(nums)
        post = [1] * len(nums)

        pre[0] = 1
        for i in range(1, len(nums)):
            pre[i] = pre[i - 1] * nums[i - 1]

        post[len(post) - 1] = 1
        for i in range(len(nums) - 2, -1, -1):
            post[i] = post[i + 1] * nums[i + 1]

        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = pre[i] * post[i]

        return res


if __name__ == "__main__":
    sol = Solution()
    nums = [-1, 1, 0, -3, 3]

    print(sol.productExceptSelf(nums))
