class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == '0':
            return 0
        if len(s) == 1:
            return 1
        x = 1
        y = 1
        for i in range(1, len(s)):
            tmp = y
            y = 0
            if s[i] != '0':
                y+= tmp
            if int(s[i-1:i+1]) <= 26 and s[i-1] != '0':
                y+= x
            x = tmp
        return y

            
        