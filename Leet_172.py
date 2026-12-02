class Solution:
    def trailingZeroes(self, n: int) -> int:
        res = 0 
        # jya sudhi 0 no ave 
        while n > 0 :
            
            # n = n // 5 karvathi apde total 'n' ma 5 na ketla factors che aa calulate karva mate...
            n //= 5 

            # jetla divide kari pacchi remain 'n' hoy te number of zero hoy (number of multiple of 5 in number)
            res += n 
            # mathematically represented by : [n/5] + [n / 25] + [n / 125] and so on ... 

        return res 