class Solution:
    def firstUniqChar(self, s: str) -> int:
        c=Counter(s)
        for i,a in enumerate(s):
            if c[a]==1:
                return i
        return -1
        