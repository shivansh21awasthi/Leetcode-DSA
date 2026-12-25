class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1
        n = min(n, 3)
        if presses == 1:
            return 2 if n == 1 else (3 if n == 2 else 4)
        if presses == 2:
            return 2 if n == 1 else (4 if n == 2 else 7)
        return 2 if n == 1 else (4 if n == 2 else 8)