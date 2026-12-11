class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # make a dfs on indexes
        # and run the dfs only on the valid ones

        rows = len(board)
        cols = len(board[0])
        possible = [(1,0), (-1,0), (0,1), (0,-1)]


        def dfs(row, col, idx):

            if row<0 or col<0 or row>=rows or col>=cols or board[row][col] == ".":
                return False
            
            if idx == len(word):
                return True
            
            if board[row][col] != word[idx]:
                return False

            if board[row][col] == word[idx]:
                board[row][col] = "."
                return dfs(row+1, col, idx+1) or dfs(row-1, col, idx+1) or dfs(row, col+1, idx+1) or dfs(row, col-1, idx+1)


        for row in range(rows):
            for col in range(cols):
                if board[row][col] == word[0]:
                    if dfs(row, col, 0):
                        return True

        
        return False