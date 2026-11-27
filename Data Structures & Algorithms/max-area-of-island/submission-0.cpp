class Solution {
public:
    int dfs(vector<vector<int>>& grid, int r, int c, int &count) {
        int rows = grid.size();
        int cols = grid[0].size();
        if (r < 0 || c < 0 || r >= rows || c >= cols || grid[r][c] != 1) {return 0;}
        count++;
        grid[r][c] = 0;
        dfs(grid, r-1, c, count);
        dfs(grid, r+1, c, count);
        dfs(grid, r, c-1, count);
        dfs(grid, r, c+1, count);
        return count;

    }
    int maxAreaOfIsland(vector<vector<int>>& grid) {
        int rows = grid.size();
        int cols = grid[0].size();
        int res = 0;
        int count = 0;
        for (int r = 0; r < rows; r++) {
            for (int c = 0; c < cols; c++) {
                res = max(res, dfs(grid, r, c, count));
                count = 0;
            }
        }
        return res;
    }
};
