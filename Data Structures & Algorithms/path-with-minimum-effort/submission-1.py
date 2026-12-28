class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        # fastest way from 0,0 to m-1, n-1
        # => dijkstra
        def is_within_bound(row, col):
            return 0 <= row < len(heights) and 0 <= col < len(heights[0])
        
        m, n = len(heights), len(heights[0])
        min_heap = [(0, 0 ,0)] # diff, row, col
        visited = set()
        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]

        while min_heap:
            diff, row, col = heapq.heappop(min_heap)
            if (row, col) in visited:
                continue
            
            visited.add((row, col))

            if row == m - 1 and col == n - 1:
                return diff
            
            for dr, dc in DIRS:
                nr, nc = row + dr, col + dc
                if is_within_bound(nr, nc) and (nr, nc) not in visited:
                    new_diff = max(diff, abs(heights[row][col] - heights[nr][nc]))

                    heapq.heappush(min_heap, (new_diff, nr, nc))
        return 0

