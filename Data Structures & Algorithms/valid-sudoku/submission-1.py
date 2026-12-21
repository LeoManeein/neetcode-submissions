class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        squaremap = defaultdict(set)
        for i in range(9):
            rowvalid = set()
            colvalid = set()
            for j in range(9):
                if board[i][j] in rowvalid or board[j][i] in colvalid:
                    return False
                if board[i][j] != '.':
                    rowvalid.add(board[i][j])
                if board[j][i] != '.':
                    colvalid.add(board[j][i])
                si, sj = i // 3, j // 3
                if board[i][j] != '.':
                    if board[i][j] in squaremap[(si,sj)]:
                        return False
                    squaremap[(si,sj)].add(board[i][j])
        return True