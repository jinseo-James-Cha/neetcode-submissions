from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # topological sort
        indegree = [0] * numCourses
        adjacent_list = defaultdict(list)
        for a, b in prerequisites:
            indegree[b] += 1
            adjacent_list[a].append(b)
        
        queue = deque()
        # initial
        for course, cnt in enumerate(indegree):
            if cnt == 0:
                queue.append(course)

        finish = 0
        while queue:
            curr = queue.popleft()
            finish += 1

            for neighbor in adjacent_list[curr]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
        return numCourses == finish