from collections import defaultdict
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # dijkstra
        graph = defaultdict(list)
        for u, v, t in times:
            graph[u].append((v, t))
        
        network_time = [float('inf')] * (n + 1)
        network_time[0] = 0
        network_time[k] = 0
        minHeap = [(0, k)]
        while minHeap:
            curr_time, curr_node = heapq.heappop(minHeap)
            if curr_time > network_time[curr_node]:
                continue
            
            for next_node, next_time in graph[curr_node]:
                total_time = curr_time + next_time
                if network_time[next_node] > total_time:
                    network_time[next_node] = total_time
                    heapq.heappush(minHeap, (total_time, next_node))

        return -1 if max(network_time) == float('inf') else max(network_time)

