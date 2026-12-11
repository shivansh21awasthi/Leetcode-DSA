class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False
        pref = [-1] * (n + 1)
        pref[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            j += 1
            pref[i + 1] = j
        if pref[n] != -1:
            return True
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        for i in range(n):
            if pref[i] != -1 and suff[i + 1] != -1 and pref[i] < suff[i + 1]:
                return True

        return False