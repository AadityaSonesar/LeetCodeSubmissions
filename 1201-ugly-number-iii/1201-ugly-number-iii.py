class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        low=1
        high=2*10**9
        # ab=math.lcm(a,b)
        # bc=math.lcm(b,c)
        # ac=math.lcm(a,c)
        # abc=math.lcm(a,b,c)
        while low<high:
            mid=low+(high-low)//2
            count= mid//a + mid//b + mid//c - mid//math.lcm(a,b)- mid//math.lcm(b,c)- mid//math.lcm(a,c) + mid//math.lcm(a,b,c)
            
            if n<=count:
                high=mid
            else:
                low=mid+1

        return low