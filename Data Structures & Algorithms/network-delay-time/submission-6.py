class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        """
        n and 1 - n nodes
        u, v , t => u ----time---> v
        k is the start
        """
        # dijkstra
        edges = defaultdict(list)
        for u, v, t in times:
            edges[u].append((v, t))
        
        minHeap = [(0, k)]
        visited = set()
        t = 0
        while minHeap:
            curr_t, curr_n = heapq.heappop(minHeap)
            if curr_n in visited:
                continue
            visited.add(curr_n)
            t = curr_t
            for next_n, next_t in edges[curr_n]:
                if next_n not in visited:
                    heapq.heappush(minHeap, (curr_t + next_t, next_n))
        return t if len(visited) == n else -1

        # bell-man ford
        dist = [float('inf')] * n
        dist[k-1] = 0
        for _ in range(n - 1):
            for u, v, t in times:
                if dist[u-1] + t < dist[v-1]:
                    dist[v-1] = dist[u-1] + t
        max_dist = max(dist)
        return max_dist if max_dist < float('inf') else -1