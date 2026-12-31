class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        a,b=edges[1]
        if a in edges[0]:
            return a
        else:
            return b    
        