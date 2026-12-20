class Solution:
    def trap(self, h: List[int]) -> int:
        l,r=0,len(h)-1
        lmax=rmax=water=0

        while l<r:
            if h[l]<h[r]:
                lmax=max(lmax,h[l])
                water+=lmax-h[l]
                l+=1
            else:
                rmax=max(rmax,h[r])
                water+=rmax-h[r]
                r-=1
        return water