class Solution:
    def secondHighest(self, s: str) -> int:
        digit={int(c) for c in s if c.isdigit()}
        if len(digit)>0:
            digit.remove(max(digit))
            if len(digit)>0:
                return max(digit)
            else:
                return -1
        else:
            return -1

        