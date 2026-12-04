class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        """
        sea level
        
        pacific => top and left sides
        atlantic => bottom right sides

        water flows to equal or lower



        """
        # DFS
        m, n = len(heights), len(heights[0])
        pac = set()
        atl = set()

        def is_within_bound(row, col):
            return 0 <= row < m and 0 <= col < n

        DIRS = [(1,0), (-1,0), (0,1), (0,-1)]
        def dfs(row, col, visited):
            visited.add((row, col))
            for dr, dc in DIRS:
                nr, nc = row + dr, col + dc
                if not is_within_bound(nr, nc):
                    continue

                if (nr, nc) in visited:
                    continue
                
                if heights[row][col] > heights[nr][nc]:
                    continue
                
                dfs(nr, nc, visited)

        # Top pacific and bottom atlantic
        for col in range(n):
            dfs(0, col, pac)
            dfs(m - 1, col, atl)
        
        # left pacific and right atlantic
        for row in range(m):
            dfs(row, 0, pac)
            dfs(row, n - 1, atl)

        res = []
        for row in range(m):
            for col in range(n):
                if (row, col) in pac and (row, col) in atl:
                    res.append([row, col])
        return res