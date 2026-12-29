class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # minimum weight, connect all nodes
        # dijkstra(min_heap)
        edges = defaultdict(list)
        for u, v, w in times:
            edges[u].append((v, w))
        
        min_heap = [(0, k)]
        visited = set()
        time = 0
        while min_heap:
            curr_time, curr_node = heapq.heappop(min_heap)
            if curr_node in visited:
                continue
            
            visited.add(curr_node)
            time = curr_time
            for next_node, next_time in edges[curr_node]:
                if next_node in visited:
                    continue
                
                heapq.heappush(min_heap, (curr_time + next_time, next_node))
        
        return time if len(visited) == n else -1