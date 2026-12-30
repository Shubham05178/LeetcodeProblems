class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        hm=Counter(arr)
        for ar in arr:
            if hm[ar]==1:
                if k==1:
                    return ar
                k-=1
        return ""
        