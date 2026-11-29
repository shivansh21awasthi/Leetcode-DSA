from typing import List

class Solution:
    def friendRequests(
        self, n: int, restrictions: List[List[int]], requests: List[List[int]]
    ) -> List[bool]:
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            if pu == pv:
                ans.append(True)
                continue

            allowed = True
            for x, y in restrictions:
                px = find(x)
                py = find(y)
                if (pu == px and pv == py) or (pu == py and pv == px):
                    allowed = False
                    break

            ans.append(allowed)
            if allowed:
                parent[pu] = pv

        return ans