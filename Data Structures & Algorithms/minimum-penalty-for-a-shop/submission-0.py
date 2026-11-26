class Solution:
    def bestClosingTime(self, customers: str) -> int:
        penalty = customers.count('Y')
        minm = penalty
        n = len(customers)
        hrs= 0
        for i,ch in enumerate(customers):
            if ch == 'Y':
                penalty -= 1
            else:
                penalty += 1
            if penalty < minm:
                minm = penalty
                hrs = i+1
        return hrs