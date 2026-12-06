class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:
        adj = defaultdict(list)
        out_deg = defaultdict(int)
        in_deg = defaultdict(int)

        for u, v in pairs:
            adj[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start = pairs[0][0]
        for u in out_deg:
            if out_deg[u] - in_deg[u] == 1:
                start = u
                break

        stack = [start]
        path = []

        while stack:
            u = stack[-1]
            if adj[u]:
                v = adj[u].pop()
                stack.append(v)
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]