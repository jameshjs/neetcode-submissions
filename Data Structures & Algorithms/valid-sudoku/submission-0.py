class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        for i in range(len(board)):
            vert = []
            for j in range(len(board)):
                if board[j][i] in vert and board[j][i] != ".":
                    print("vert")
                    return False
                else:
                    vert.append(board[j][i])

        for i in range(len(board)):
            hor = []
            for j in range(len(board)):
                if board[i][j] in hor and board[i][j] != ".":
                    print("hor")
                    return False
                else:
                    hor.append(board[i][j])
        
        for x in range(3):
            for y in range (3):
                block = []
                for k in range(x*3,x*3+3):
                    for t in range(y*3,y*3+3):
                        if board[k][t] in block and board[k][t] != ".":
                            print("block")
                            return False
                        else:
                            block.append(board[k][t])

        return True    