class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        # typical graph problem. we are asked to count the number of islands on the grid. and island is made up of 1s that are adjacent to each other. which means only up, down and right and left. so we travserse our grid, and the first time we encounter a 1, we trigger bfs and keep doing do until there are no ones in the vincinity. We also count the number of times we run bfs and that would be our number of islands which we return. Another thing is we need to make sure we mark each one as visited once we have visited to ensure not visiting the same cell twice. 

        # so the trick here is you setup the traversal of the grid, and then when you find a '1' you trigger bfs. Each time bfs is triggered, you add to the number of islands. From there you define you bfs function, which uses a queue. you pop from the left the coords that were alread entered, and then you use our directions array to explore all the different cells you can visit from that one. for each of those cells we check if its in bounds, if its equal to one and if it is not in visited. only if all those conditions are met do we then add it to out queue. We keep going until the queue is empty!

        if not grid:
            return 0

        rows, cols = len(grid), len(grid[0])
        visited = set()
        number_of_islands = 0
                    # left, right, down, up
        directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]

        def bfs(r, c):
            q = collections.deque()
            visited.add((r, c))
            q.append((r, c))

            while q:
                row, col = q.popleft()

                for delta_row, delta_column in directions:
                    new_row, new_column = row + delta_row, col + delta_column
                    if (new_row in range(rows) and new_column in range(cols) and grid[new_row][new_column] == '1' and (new_row, new_column) not in visited):
                        q.append((new_row, new_column))
                        visited.add((new_row, new_column))


        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == '1' and (r, c) not in visited:
                    bfs(r, c)
                    number_of_islands += 1

        return number_of_islands


        