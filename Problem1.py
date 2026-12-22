# Time Complexity : O(mxn)
# Space Complexity : O(mxn)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Use DFS and recurse on each 1.
#          2. During each recursion update the current cell to "2" to avoid duplicate recursion calls.
#          3. Since the 1s are updated to 2s during the recursion, each new recursive call on an unvisited 1 can be counted as a new island. So, we increase the count by 1.

# DFS: Time & Space - O(m x n)
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        dirs = {(-1,0), (1,0), (0,-1), (0,1)}
        ROWS = len(grid)
        COLS = len(grid[0])
        count = 0

        def _findIsland(r, c):
            if r < 0 or r >= ROWS or c < 0 or c >= COLS or grid[r][c] != "1":
                return

            grid[r][c] = "2"

            for dr, dc in dirs:
                _findIsland(r + dr, c + dc)

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    count += 1
                    _findIsland(r, c)
                    
        return count
    
# BFS: TIme - O(mxn), Space: O(min(m,n))
# from collections import deque
# from typing import Optional
# from typing import List
# class Solution:
#     def numIslands(self, grid: List[List[str]]) -> int:
#         dirs = {(-1,0), (1,0), (0,-1), (0,1)}
#         ROWS = len(grid)
#         COLS = len(grid[0])
#         count = 0
#         q = deque()

#         for r in range(ROWS):
#             for c in range(COLS):
#                 if grid[r][c] == "1":
#                     count += 1
#                     grid[r][c] = "2"
#                     q.append((r, c))

#                     while q:
#                         cr, cc = q.popleft()

#                         for dr, dc in dirs:
#                             nr = cr + dr
#                             nc = cc + dc

#                             if 0 <= nr < ROWS and 0 <= nc < COLS and grid[nr][nc] == "1":
#                                 grid[nr][nc] = "2"
#                                 q.append((nr, nc))
#         return count
        