class Solution {
public:
    void dfs(vector<vector<char>>& grid, int r, int c) {
                int rows = grid.size(), cols = grid[0].size();
                if (r < 0 || c < 0 || r >= rows || c >= cols || grid[r][c] != '1') { return; }
                grid[r][c] = 0;
                dfs(grid, r + 1, c);       // down
                dfs(grid, r - 1, c);       // up
                dfs(grid, r, c + 1);       // right
                dfs(grid, r, c - 1);       // left
            };
    int numIslands(vector<vector<char>>& grid) {
        if (grid.empty() || grid[0].empty()) return 0;
        int count = 0;
        int m = grid.size(), n = grid[0].size();

        for (int r = 0; r < m; r++) {
            for (int c = 0; c< n; c++) {
                if (grid[r][c] == '1') {
                    count++;
                    dfs(grid, r, c);
                }
            }
        }
        return count;


    }
};
