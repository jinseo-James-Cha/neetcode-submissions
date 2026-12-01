class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        """
        1 == land
        0 == water
        """
        # bfs
        rows, cols = len(grid), len(grid[0])
        visited = set()
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        def bfs(r, c):
            queue = deque([(r, c)])
            visited.add((r, c))
            perimeter = 0

            while queue:
                x, y = queue.popleft()
                for dx, dy in directions:
                    nx, ny = x + dx, y + dy
                    if (nx < 0 or ny < 0 or nx >= rows or
                        ny >= cols or grid[nx][ny] == 0
                    ):
                        perimeter += 1
                    elif (nx, ny) not in visited:
                        visited.add((nx, ny))
                        queue.append((nx, ny))
            return perimeter

        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return bfs(i, j)
        return 0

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