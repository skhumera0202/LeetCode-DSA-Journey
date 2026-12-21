

class Solution:
    def solveSudoku(self, board):

        digits = set("123456789")
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        for r in range(9):
            for c in range(9):
                num = board[r][c]

                if num != ".":
                    b = (r // 3) * 3 + (c // 3)

                    rows[r].add(num)
                    cols[c].add(num)
                    boxes[b].add(num)

        def backtrack():

            best_options = None
            best_row = -1
            best_col = -1

            for r in range(9):
                for c in range(9):

                    if board[r][c] == ".":

                        b = (r // 3) * 3 + (c // 3)

                        options = digits - rows[r] - cols[c] - boxes[b]

                        if not options:
                            return False

                        if best_options is None or len(options) < len(best_options):
                            best_options = options
                            best_row = r
                            best_col = c

                        if len(best_options) == 1:
                            break

                if best_options is not None and len(best_options) == 1:
                    break
            if best_options is None:
                return True

            r = best_row
            c = best_col
            b = (r // 3) * 3 + (c // 3)

            for num in sorted(best_options):

                board[r][c] = num

                rows[r].add(num)
                cols[c].add(num)
                boxes[b].add(num)

                if backtrack():
                    return True

                board[r][c] = "."

                rows[r].remove(num)
                cols[c].remove(num)
                boxes[b].remove(num)

            return False

        backtrack()
