class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        # traverse a grid composed of 1s for land, and 0s for water
        # any plots of land connected vertically, or horizontally is an island

        # Locate every island in the grid, and return the one with largest area. Area is number of plots of land in an given island

        # if no island exist we return 0

        if not grid:
            return 0
                    # left, right, up, down    
        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]

        rows, cols = len(grid), len(grid[0])
        visited = set()
        self.maxArea = 0

        def bfs(r, c):
            area = 1
            visited.add((r, c))

            q = collections.deque()
            q.append((r, c))

            while q:
                row, col = q.popleft()
                for delta_row, delta_column in directions:
                    new_row, new_column = row + delta_row, col + delta_column
                    if (new_row in range(rows) and new_column in range(cols) and grid[new_row][new_column] == 1 and (new_row, new_column) not in visited):
                        area += 1
                        q.append((new_row, new_column))
                        visited.add((new_row, new_column))

            self.maxArea = max(area, self.maxArea)




        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    bfs(r, c)
        return self.maxArea




        


        