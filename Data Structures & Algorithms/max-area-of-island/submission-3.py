class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        """
        0 == water
        1 == land

        maximum area of islands.
        """
        def is_within_bounds(row, col):
            return 0 <= row < len(grid) and 0 <= col < len(grid[0])

        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(row, col):
            res = 1 # default area for current cell

            for dr, dc in DIRS:
                nr, nc = row + dr, col + dc
                if is_within_bounds(nr, nc) and grid[nr][nc] == 1:
                    grid[nr][nc] = 0
                    res += dfs(nr, nc)
            return res
            
        max_area = 0
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    grid[row][col] = 0
                    max_area = max(max_area, dfs(row, col))
        return max_area