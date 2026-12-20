#Problem 1

# Traverse every cell in the grid.
# When a '1' (land) cell is found:
#   Increment the island count.
#   Start BFS from that cell.
# In BFS:
#   Push the starting cell into a queue and mark it as '0'.
#   While the queue is not empty:
#       Pop a cell.
#       Explore its 4 neighbors (up, down, left, right).
#       If a neighbor is land, mark it as '0' and add it to the queue.
# Continue scanning the grid.
# Return the total number of islands.

#T: O(m*n)
#S: O(m*n), Where m is the number of rows and n is the number of columns in the grid.

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        islands = 0
        directions = [[0,1], [0,-1], [1,0], [-1,0]]

        def bfs(r, c):
            q = deque()
            if (0 <= r < rows and 0 <= c < cols and grid[r][c] == "1"):
                grid[r][c] = "0"
                q.append((r, c))

            while q:
                row, col = q.popleft()
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    bfs(r, c)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    bfs(r, c)
                    islands += 1

        return islands