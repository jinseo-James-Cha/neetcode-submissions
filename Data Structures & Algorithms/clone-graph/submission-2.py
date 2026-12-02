from collections import deque
"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # BFS
        if not node:
            return None

        clone_map = {None: None}
        clone_map[node] = Node(node.val)
        queue = deque([node])
        while queue:
            curr = queue.popleft()
            for neighbor in curr.neighbors:
                if neighbor not in clone_map:
                    clone_map[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                clone_map[curr].neighbors.append(clone_map[neighbor])
        return clone_map[node]


        # DFS and hashmap
        def dfs(node):
            if node in clone_map:
                return clone_map[node]
            
            new_node = Node(node.val)
            clone_map[node] = new_node
            for neighbor in node.neighbors:
                new_node.neighbors.append(dfs(neighbor))
            
            return new_node

        clone_map = {None: None}
        return dfs(node)