from collections import defaultdict

from main import SpaceComplexity, TimeComplexity

# becuase its fixed 9x9 size
TIME_COMPLEXITY = TimeComplexity.CONSTANT
SPACE_COMPLEXITY = SpaceComplexity.CONSTANT


class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = defaultdict(set)
        cols = defaultdict(set)
        indexes = defaultdict(set)

        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val == ".":
                    continue

                if (
                    board[i][j] in rows[i]
                    or board[i][j] in cols[j]
                    or board[i][j] in indexes[(i // 3, j // 3)]
                ):
                    return False

                rows[i].add(board[i][j])
                cols[j].add(board[i][j])
                indexes[(i // 3, j // 3)].add(board[i][j])

        return True


if __name__ == "__main__":
    board = [
        [".", ".", "4", ".", ".", ".", "6", "3", "."],
        [".", ".", ".", ".", ".", ".", ".", ".", "."],
        ["5", ".", ".", ".", ".", ".", ".", "9", "."],
        [".", ".", ".", "5", "6", ".", ".", ".", "."],
        ["4", ".", "3", ".", ".", ".", ".", ".", "1"],
        [".", ".", ".", "7", ".", ".", ".", ".", "."],
        [".", ".", ".", "5", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", ".", ".", "."],
        [".", ".", ".", ".", ".", ".", ".", ".", "."],
    ]
    sol = Solution()
    print(sol.isValidSudoku(board))
