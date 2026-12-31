class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])
        for i in range(9):
            seen = set()
            for j in range(9):
                if board[j][i] == ".":
                    continue
                if board[j][i] in seen:
                    return False
                seen.add(board[j][i])
        for start_row in range(0, 9, 3):
            for start_col in range(0, 9, 3):
                seen = set()
                # Iterate through the 3x3 cells inside that box
                for i in range(start_row, start_row + 3):
                    for j in range(start_col, start_col + 3):
                        val = board[i][j]
                        if val == ".":
                            continue
                        if val in seen:
                            return False
                        seen.add(val)

        return True


                    