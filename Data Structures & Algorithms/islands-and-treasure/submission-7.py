from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        """
        -1 == water , cannot go 
        0 == treasure chest
        INF == land can go, 

        nearest = keep minimum distance
        """
        INF = 2**31 - 1
        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        def is_within_bound(row, col):
            return 0 <= row < len(grid) and 0 <= col < len(grid[0])


        queue = deque()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 0:
                    queue.append((row, col))

        while queue:
            r, c = queue.popleft()

            for dr, dc in DIRS:
                nr, nc = r + dr, c + dc

                if not is_within_bound(nr, nc):
                    continue

                if grid[nr][nc] != INF:
                    continue

                grid[nr][nc] = grid[r][c] + 1
                queue.append((nr, nc))



        # DFS
        # def dfs(row, col, distance):
        #     for dr, dc in DIRS:
        #         nr, nc = row + dr, col + dc
        #         if not is_within_bound(nr, nc):
        #             continue
                
        #         if grid[nr][nc] == -1:
        #             continue
                
        #         if grid[nr][nc] < distance + 1:
        #             continue
                
        #         grid[nr][nc] = distance + 1
        #         dfs(nr, nc, distance + 1)

        # for row in range(len(grid)):
        #     for col in range(len(grid[0])):
        #         if grid[row][col] == 0:
        #             dfs(row, col, 0)
        
