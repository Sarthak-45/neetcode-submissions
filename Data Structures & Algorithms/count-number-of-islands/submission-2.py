class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0
        island = 0
        visit = set()
        rows, cols = len(grid), len(grid[0])
        def bfs(r,c):
            q = deque()
            q.append((r,c))
            visit.add((r,c))
            while q:
                row, col = q.popleft()
                direction = [[1,0],[0,1],[-1,0],[0,-1]]
                for dr, dc in direction:
                    r, c = row + dr, col + dc
                    if (r < 0 or r >= rows or c < 0 or c >= cols):
                        continue
                    if (grid[r][c] == "1" and (r,c) not in visit):
                        q.append((r,c))
                        visit.add((r,c))
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r,c) not in visit:
                    bfs(r,c)
                    island += 1
        return island           