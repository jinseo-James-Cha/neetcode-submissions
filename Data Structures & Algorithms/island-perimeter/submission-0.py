class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        """
        1 == land
        0 == water
        """

        # dfs
        def is_within_bounds(row, col):
            return 0 <= row < len(grid) and 0 <= col < len(grid[0])

        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(row, col):
            visited.add((row, col))
            res = 0
            for dr, dc in DIRS:
                nr, nc = dr + row, dc + col
                if not is_within_bounds(nr, nc):
                    res += 1
                elif grid[nr][nc] == 0:
                    res += 1
                elif (nr, nc) not in visited:
                    res += dfs(nr, nc)
            return res

        visited = set()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    return dfs(row, col)
        
        return 0