class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1

        rows, cols = len(grid), len(grid[0])
    #left , right , up and down
        directions = [[-1, 0], [1, 0], [0, 1], [0, -1]]
        time, fresh = 0, 0
        q = collections.deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))
        

        while q and fresh > 0 :
            for i in range(len(q)):
                row, col = q.popleft()
                for delta_row, delta_column in directions:
                    new_row, new_column = row + delta_row, col + delta_column
                    if ( new_row in range(rows) and new_column in range(cols) and grid[new_row][new_column] == 1):
                        q.append((new_row, new_column))
                        grid[new_row][new_column] = 2
                        fresh -= 1
            time += 1



        
        return time if fresh == 0 else -1

               