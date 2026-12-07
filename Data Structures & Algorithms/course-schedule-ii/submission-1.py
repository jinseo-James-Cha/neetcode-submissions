class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # topological sort
        indegree = [0] * numCourses
        graph = defaultdict(list)
        for a, b in prerequisites:
            graph[a].append(b)
            indegree[b] += 1
        
        queue = deque()
        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)
        
        res = []
        while queue:
            curr = queue.popleft()
            res.append(curr)
            for neighbor in graph[curr]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        
        return res[::-1] if len(res) == numCourses else []