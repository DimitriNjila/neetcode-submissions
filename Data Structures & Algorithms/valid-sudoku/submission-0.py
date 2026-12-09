class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # 1. Validate Rows
        for r in range(9):
            seen = set()
            for c in range(9):
                val = board[r][c]
                if val != ".":
                    if val in seen:
                        return False
                    seen.add(val)

        # 2. Validate Columns
        for c in range(9):
            seen = set()
            for r in range(9):
                val = board[r][c]
                if val != ".":
                    if val in seen:
                        return False
                    seen.add(val)

        # 3. Validate 3x3 Boxes
        for box_r in range(0, 9, 3):
            for box_c in range(0, 9, 3):
                seen = set()
                # Loop inside the specific 3x3 box
                for r in range(box_r, box_r + 3):
                    for c in range(box_c, box_c + 3):
                        val = board[r][c]
                        if val != ".":
                            if val in seen:
                                return False
                            seen.add(val)

        # If nothing failed, the board is valid
        return True

        