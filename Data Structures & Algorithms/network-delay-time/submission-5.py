class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        """
        n and 1 - n nodes
        u, v , t => u ----time---> v
        k is the start
        """

        dist = [float('inf')] * n
        dist[k-1] = 0
        for _ in range(n - 1):
            for u, v, t in times:
                if dist[u-1] + t < dist[v-1]:
                    dist[v-1] = dist[u-1] + t
        max_dist = max(dist)
        return max_dist if max_dist < float('inf') else -1