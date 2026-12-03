class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        """
        0 - empty
        1 - fresh
        2 - rotten

        impossible = return -1
        """
        # BFS
        def is_within_bound(row, col):
            return 0 <= row < len(grid) and 0 <= col < len(grid[0])

        minutes = 0
        fresh = 0
        queue = deque()
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    fresh += 1
                elif grid[row][col] == 2:
                    queue.append((row, col))

        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        while fresh > 0 and queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in DIRS:
                    nr, nc = r + dr, c + dc
                    if not is_within_bound(nr, nc):
                        continue
                    
                    if grid[nr][nc] != 1:
                        continue

                    fresh -= 1
                    grid[nr][nc] = 2
                    queue.append((nr, nc))
                
            minutes += 1        
        return minutes if fresh == 0 else -1
                


