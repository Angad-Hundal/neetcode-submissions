class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:


        rows = len(board)
        cols = len(board[0])

        def dfs(row, col, idx):

            if idx == len(word):
                return True
            
            if (row<0 or col<0 or row>=rows or col>=cols or board[row][col] == "."):
                return False
            
            # now I have all checked tha base case
            # call all the possible options

            if board[row][col] == word[idx]:
                temp = board[row][col]
                board[row][col] = "."

                found = (dfs(row+1, col, idx+1) or dfs(row-1, col, idx+1) or dfs(row, col+1, idx+1) or dfs(row, col-1, idx+1))

                board[row][col] = temp
                return found
            
            else:
                return False
            


        for row in range(rows):
            for col in range(cols):
                if board[row][col] == word[0]:
                    if dfs(row, col, 0):
                        return True

        return False
        