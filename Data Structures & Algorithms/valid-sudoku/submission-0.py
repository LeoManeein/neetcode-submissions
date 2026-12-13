class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        colsets = [set() for _ in range(9)]
        squaresets = defaultdict(set)
        for i in range(len(board)):
            rowset = set()
            for j in range(len(board)):
                if board[i][j] == '.':
                    continue
                if board[i][j] in rowset or board[i][j] in colsets[j] or board[i][j] in squaresets[(i//3,j//3)]:
                    return False
                rowset.add(board[i][j])
                colsets[j].add(board[i][j])
                squaresets[(i//3,j//3)].add(board[i][j])
    
        return True