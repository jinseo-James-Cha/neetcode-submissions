class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        """
        This problem is an Eulerian Path problem:
        we must use every ticket exactly once and form a valid path starting from "JFK".

        Hierholzer's Algorithm builds such a path by:

        - always taking an available edge,
        - going as deep as possible,
        - and adding airports to the answer only when no outgoing edges remain.
        
        => USING ALL EDGES and FIND ITS WAY => Hiorholzer's algorithm
        """
        


        adj = defaultdict(list) # sorted list ? will be better
        tickets.sort()
        for u, v in tickets[::-1]:
            adj[u].append(v)
        
        stack = ["JFK"]
        res = []
        while stack:
            curr = stack[-1]
            if not adj[curr]:
                res.append(stack.pop())
            else:
                stack.append(adj[curr].pop())
        
        return res[::-1]
