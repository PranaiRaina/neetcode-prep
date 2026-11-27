class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        adj_ls = [[] for i in range(n)]
        for u, v in edges:
            adj_ls[u].append(v)
            adj_ls[v].append(u)
        def dfs(node, par):
            if node in visited:
                return False
            
            visited.add(node)
            for nei in adj_ls[node]:
                if nei == par: continue
                if not dfs(nei, node):
                    return False
            return True

        return dfs(0, -1) and len(visited) == n