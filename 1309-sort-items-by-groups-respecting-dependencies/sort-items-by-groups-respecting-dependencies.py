from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(
        self, n: int, m: int, group: List[int], beforeItems: List[List[int]]
    ) -> List[int]:
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        item_adj = [[] for _ in range(n)]
        item_indeg = [0] * n
        group_adj = defaultdict(set)
        group_indeg = [0] * next_group

        for i in range(n):
            gi = group[i]
            for prev in beforeItems[i]:
                item_adj[prev].append(i)
                item_indeg[i] += 1
                gp = group[prev]
                if gp != gi and gi not in group_adj[gp]:
                    group_adj[gp].add(gi)
                    group_indeg[gi] += 1

        def topo_sort(num_nodes: int, adj, indeg: List[int]) -> List[int]:
            q = deque(i for i in range(num_nodes) if indeg[i] == 0)
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indeg[v] -= 1
                    if indeg[v] == 0:
                        q.append(v)
            return order if len(order) == num_nodes else []

        group_order = topo_sort(next_group, group_adj, group_indeg)
        if not group_order:
            return []

        item_order = topo_sort(n, item_adj, item_indeg)
        if not item_order:
            return []

        grouped = [[] for _ in range(next_group)]
        for item in item_order:
            grouped[group[item]].append(item)

        ans = []
        for g in group_order:
            ans.extend(grouped[g])

        return ans