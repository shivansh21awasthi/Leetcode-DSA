class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        pre=""
        for w in words:
            pre+=w
            print(pre)
            if pre==s:
                return True
        return False   
    

        