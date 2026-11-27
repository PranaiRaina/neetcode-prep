#include <queue>

class Solution {
public:
    bool canFinish(int numCourses, vector<vector<int>>& prerequisites) {
        vector<vector<int>> graph(numCourses);
        vector<int> indegree(numCourses, 0);
        queue<int> q;
        int processed = 0; 

        for (auto &edge : prerequisites) {
            int crs_a = edge[0];
            int pre_b = edge[1];
            graph[pre_b].push_back(crs_a);
            indegree[crs_a]++;
        }

        for (int i = 0; i < numCourses; i++) {
            if (indegree[i] == 0) {
                q.push(i);
            }
        }

        while (!q.empty()) {
            int v = q.front();
            q.pop();
            processed++;
            vector<int> adj_ls = graph[v];
            for (auto &n : adj_ls) {
                indegree[n]--;
                if (indegree[n] == 0) {
                    q.push(n);
                }
            }
        }
        return (processed == numCourses);

    }
};
