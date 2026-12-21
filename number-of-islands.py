class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid: return 0
        count=0
        row=len(grid)
        col=len(grid[0])
        def dfs(i,j):
            if i<0 or j<0 or i>=row or j>=col or grid[i][j]!='1':
                return
            grid[i][j]="#"
            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)

        for r in range(row):
            for c in range(col):
                if grid[r][c]=='1':
                    dfs(r,c)
                    count+=1
        return count



        