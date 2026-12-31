class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        """
        question
        minimum amount from 0,0 to m-1,n-1

        from start to end with minimum weights...
        => dijkstra(min_heap)
        """
        def is_within_bound(row, col):
            return 0 <= row < len(grid) and 0 <= col < len(grid[0])

        m,n = len(grid), len(grid[0])
        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        time = 0
        visited = set()

        min_heap = [(grid[0][0], 0, 0)] # time, row, col
        while min_heap:
            curr_t, curr_r, curr_c = heapq.heappop(min_heap)
            if (curr_r, curr_c) in visited:
                continue
            
            if curr_r == m - 1 and curr_c == n - 1:
                return curr_t
            
            visited.add((curr_r, curr_c))
            
            for dr, dc in DIRS:
                nr, nc = curr_r + dr, curr_c + dc
                if is_within_bound(nr, nc) and (nr, nc) not in visited:
                    next_t = max(curr_t, grid[nr][nc])
                    heapq.heappush(min_heap, (next_t, nr, nc))
        
        return 0


