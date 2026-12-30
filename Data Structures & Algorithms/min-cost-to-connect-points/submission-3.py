class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        xset, yset = self.find(x), self.find(y)
        if xset == yset:
            return False
        
        if self.rank[xset] < self.rank[yset]:
            self.parent[xset] = yset
        elif self.rank[xset] > self.rank[yset]:
            self.parent[yset] = xset
        else:
            self.parent[yset] = xset
            self.rank[xset] += 1
        
        return True
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        """
        Manhattan distance
        = |xi - xj| + |yi - yj|
        
        return the minimum cost
        connect all nodes with minimum cost

        """
        # Prim's algorithm
        # Prim's Algorithm grows the MST one node at a time:

        # Start from any point (say point 0).
        # At every step, pick the cheapest edge that connects:
        # a point already in the MST
        # to a point not yet in the MST
        # Keep doing this until all points are included.
        # A min-heap (priority queue) is used to always get the next cheapest edge quickly.
        n = len(points)
        adj = defaultdict(list)
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                xj, yj = points[j]
                dist = abs(xi - xj) + abs(yi - yj)
                adj[i].append((dist, j))
                adj[j].append((dist, i))
        
        res = 0
        visited = set()
        min_heap = [(0, 0)]
        while len(visited) < n:
            cost, i = heapq.heappop(min_heap)
            if i in visited:
                continue
            
            res += cost
            visited.add(i)
            for neighbor_cost, neighbor in adj[i]:
                if neighbor not in visited:
                    heapq.heappush(min_heap, (neighbor_cost, neighbor))
        return res

        # Kruskal's Algorithm fits naturally:

        # Treat each point as a node.
        # Treat the distance between every pair of points as an edge weight.
        # Always choose the cheapest edge that connects two different components.
        # Avoid cycles while connecting all nodes.
        edges = []
        n = len(points)
        for i in range(n):
            xi, yi = points[i]
            for j in range(i + 1, n):
                xj, yj = points[j]
                mahattan_distance = abs(xi - xj) + abs(yi - yj)
                edges.append((mahattan_distance, i, j))
        
        edges.sort()

        uf = UnionFind(n)
        res = 0
        for dist, u, v in edges:
            if uf.union(u,v):
                res += dist
        return res

        


