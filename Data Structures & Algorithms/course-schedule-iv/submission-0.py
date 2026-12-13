class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        """
        a -> b

        3 -> 2 -> 1 -> 0
        """
        # topological sort
        adj = defaultdict(set)
        indegree = [0] * numCourses
        isPrereq = defaultdict(set)

        for pre, crs in prerequisites:
            adj[pre].add(crs)
            indegree[crs] += 1
        
        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
        
        while queue:
            node = queue.popleft()
            for neighbor in adj[node]:
                isPrereq[neighbor].add(node)
                isPrereq[neighbor].update(isPrereq[node])
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        
        return [u in isPrereq[v] for u,v in queries]
