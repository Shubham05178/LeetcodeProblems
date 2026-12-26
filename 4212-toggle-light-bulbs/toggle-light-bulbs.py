class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        hm={}
        for ar in bulbs:
            hm[ar]=hm.get(ar,0)+1
        res=[]
        for i in range(1,101):
            if i in hm and hm[i]%2==1:
                res.append(i)
        return res