class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        'X' or 'O'
        Connect = horizontally or vertically
        Region = connect O cells 
        Surround: O surround by X
        """
        def is_within_bound(row, col):
            return 0 <= row < len(board) and 0 <= col < len(board[0])

        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(row, col):
            board[row][col] = "E"
            for dr, dc in DIRS:
                nr, nc = row + dr, col + dc
                if not is_within_bound(nr, nc):
                    continue
                
                if board[nr][nc] != "O":
                    continue

                dfs(nr, nc)
                
        # first row and last row
        m,n = len(board), len(board[0])
        for col in range(n):
            if board[0][col] == "O":
                dfs(0, col)
            
            if board[m-1][col] == "O":
                dfs(m-1, col)

        # left col and right col
        for row in range(m):
            if board[row][0] == "O":
                dfs(row, 0)
            
            if board[row][n-1] == "O":
                dfs(row, n-1)

        for row in range(m):
            for col in range(n):
                if board[row][col] == "O":
                    board[row][col] = "X"
                elif board[row][col] == "E":
                    board[row][col] = "O"


