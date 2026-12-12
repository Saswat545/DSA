class Solution:
    def mySqrt(self, x: int) -> int:
        if x < 2:
            return x
            
        l = 1
        r = x // 2
        
        while l <= r:
            mid = (l + r) // 2
            mull = mid * mid
            
            if mull == x:
                return mid
            elif mull < x:
                l = mid + 1
            else:
                r = mid - 1
                
        return r
