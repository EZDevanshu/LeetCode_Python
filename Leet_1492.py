class Solution:
    def kthFactor(self, n: int, k: int) -> int:
        
        li = [] 

        for i in range(1, n + 1) :

            if n % i == 0 :
                li.append(i) 
            
        return li[k - 1] if len(li) >= k else -1 