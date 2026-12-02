class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        """
        '1' == land
        '0' == water
        """
        # dfs
        def is_within_bounds(row, col):
            return 0 <= row < len(grid) and 0 <= col < len(grid[0])

        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(row, col):
            grid[row][col] = '0' # mark as visited

            for dr, dc in DIRS:
                nr, nc = row + dr, col + dc
                if is_within_bounds(nr, nc) and grid[nr][nc] == '1':
                    dfs(nr, nc)

        islands = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == '1':
                    dfs(row, col)
                    islands += 1
        return islands