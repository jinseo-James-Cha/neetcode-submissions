class DSU:
    def __init__(self, n):
        self.Parent = list(range(n + 1))
        self.Size = [1] * (n + 1)

    def find(self, node):
        if self.Parent[node] != node:
            self.Parent[node] = self.find(self.Parent[node])
        return self.Parent[node]

    def union(self, u, v):
        pu = self.find(u)
        pv = self.find(v)
        if pu == pv:
            return False
        if self.Size[pu] < self.Size[pv]:
            pu, pv = pv, pu
        self.Size[pu] += self.Size[pv]
        self.Parent[pv] = pu
        return True

    def connected(self, u, v):
        return self.find(u) == self.find(v)
class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        """
        question
        minimum amount from 0,0 to m-1,n-1

        from start to end with minimum weights...
        => dijkstra(min_heap)
        """
        # Kruskal(DSU)
        N = len(grid)
        dsu = DSU(N * N)
        positions = sorted((grid[r][c], r, c) for r in range(N) for c in range(N))
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        for t, r, c in positions:
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < N and 0 <= nc < N and grid[nr][nc] <= t:
                    dsu.union(r * N + c, nr * N + nc)
            if dsu.connected(0, N * N - 1):
                return t
        return 0



        # dijkstra(min_heap)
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


