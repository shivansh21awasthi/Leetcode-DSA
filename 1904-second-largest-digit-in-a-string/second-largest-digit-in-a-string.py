class Solution:
    def secondHighest(self, s: str) -> int:
        s1=set()
        for ch in s:
            if ch.isdigit():
                s1.add(ch)
        s2=list(s1)
        s2.sort()       
        if len(s2)<2:
            return -1
        else:
            return int(s2[-2])           

        