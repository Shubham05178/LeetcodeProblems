class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        n=len(s)
        i=0
        m=len(words)
        j=0
        while i<n and j<m:
            print(s[i: i+len(words[j])])
            print(words[j])
            if s[i: i+len(words[j])]!=words[j]:
                return False
            i+=len(words[j])
            j+=1
        if i<n:
            if j==m:
                return False
        return True
        