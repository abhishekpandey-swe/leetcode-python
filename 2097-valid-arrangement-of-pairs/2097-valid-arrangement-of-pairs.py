class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        graph = {}
        in_deg, out_deg = {}, {}
        for u, v in pairs:
            graph.setdefault(u, []).append(v)
            out_deg[u] = out_deg.get(u, 0) + 1
            in_deg[v] = in_deg.get(v, 0) + 1

        start = pairs[0][0]
        for u in out_deg:
            if out_deg[u] - in_deg.get(u, 0) == 1:
                start = u
                break

        ans = []
        stack = [start]
        while stack:
            u = stack[-1]
            if graph.get(u):
                v = graph[u].pop()   # O(1) edge removal
                stack.append(v)
            else:
                stack.pop()
                if stack:
                    ans.append([stack[-1], u])
        return ans[::-1]