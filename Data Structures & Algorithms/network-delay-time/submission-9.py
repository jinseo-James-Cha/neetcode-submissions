class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # connect all node from k with minimum time
        # => dijkstra, min heap
        edges = defaultdict(list)
        for u, v, t in times:
            edges[u].append((v, t))

        visited = set()
        min_heap = [(0, k)] # initial (time, node)
        t = 0
        while min_heap:
            curr_time, curr_node = heapq.heappop(min_heap)
            if curr_node in visited:
                continue
            
            visited.add(curr_node)
            t = curr_time
            for next_node, next_time in edges[curr_node]:
                if next_node not in visited:
                    heapq.heappush(min_heap, (curr_time + next_time, next_node))
        
        return t if len(visited) == n else -1

        
