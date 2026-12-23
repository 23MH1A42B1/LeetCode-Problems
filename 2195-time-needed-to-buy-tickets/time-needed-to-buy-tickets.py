class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        count = 0

        while True:
            front = tickets.pop(0) - 1
            count += 1
            if k == 0:
                if front == 0:
                    return count  
                k = len(tickets)
            else:
                k -= 1 
            if front > 0:
                tickets.append(front)