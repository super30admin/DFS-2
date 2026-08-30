//DFS
//Stack space can be less than o(mxn) in worst case where all of them are 1s.
// Time complexity :O(mxn)



class Solution {
    int[][] dirs = new int[][]{{0,-1}, {0,1}, {-1,0}, {1,0}};

    int m;
    int n; 
    public int numIslands(char[][] grid) {
        int count = 0;
        this.m = grid.length;
        this.n = grid[0].length;
        
        for(int i =0; i< m; i++){
            for(int j = 0; j<n; j++){

                if(grid[i][j] == '1'){
                    count++;
                    dfs(grid, i, j);
                }

            }
        }

        return count;
        
    }

    private void dfs(char[][] grid, int r , int c){
        
        if(r<0 || c <0 || r>= m || c>=n  || grid[r][c] != '1'){
            return;
        }
        grid[r][c] = '0';

        for(int[] dir : dirs){
            int nr= dir[0] + r;
            int nc = dir[1] + c;
            dfs(grid, nr,nc);
        }

    }
}
