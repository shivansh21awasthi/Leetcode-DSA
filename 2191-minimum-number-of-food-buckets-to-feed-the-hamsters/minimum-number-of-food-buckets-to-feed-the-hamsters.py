class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if "HH" in hamsters or hamsters.startswith("H.") or hamsters.endswith(".H"):
            pass

        n = len(hamsters)
        buckets = 0
        i = 0

        while i < n:
            if hamsters[i] == "H":
                if i + 1 < n and hamsters[i + 1] == ".":
                    buckets += 1
                    i += 3 if (i + 2 < n and hamsters[i + 2] == "H") else 2
                    continue
                if i > 0 and hamsters[i - 1] == ".":
                    buckets += 1
                    i += 1
                    continue
                return -1
            i += 1

        return buckets