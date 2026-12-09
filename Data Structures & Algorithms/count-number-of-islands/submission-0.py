class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visited = set()
        islands = 0
        # left, right, up, down
        directions = [[-1, 0], [1,0], [0, 1], [0, -1]]

        def bfs(r , c):
            q = collections.deque()
            visited.add((r, c))
            q.append((r, c))

            while q:
                row, col = q.popleft()
                for delta_row, delta_column in directions:
                    new_row, new_column = row + delta_row, col + delta_column
                    if (new_row in range(rows) and new_column in range(cols) and grid[new_row][new_column] == "1" and (new_row, new_column) not in visited):
                        q.append((new_row, new_column))
                        visited.add((new_row, new_column))
     
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    bfs(r, c)
                    islands += 1
        return islands
        