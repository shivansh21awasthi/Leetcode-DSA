class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        S1=[]
        seen=set()
        for a in arr:
            if a not in seen:
                S1.append(a)
                seen.add(a)
            else:
                if a in S1:

                    S1.remove(a)       
        if len(S1)<k:
            return "" 
        else:
            return S1[k-1]       
   