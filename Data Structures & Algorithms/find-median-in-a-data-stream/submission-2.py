import heapq
class MedianFinder:
    """
    1

    1 2
    -> 1, 2

    1 3 
    2
    """

    def __init__(self):
        self.first_half = [] # min heap
        self.second_half = [] # max heap

    def addNum(self, num: int) -> None:
        if self.second_half and num > self.second_half[0]:
            heapq.heappush(self.second_half, num)
        else:
            heapq.heappush(self.first_half, -num)
        
        if len(self.first_half) - len(self.second_half) > 1:
            val = -heapq.heappop(self.first_half)
            heapq.heappush(self.second_half, val)

        if len(self.second_half) - len(self.first_half) > 1:
            val = heapq.heappop(self.second_half)    
            heapq.heappush(self.first_half, -val)

    def findMedian(self) -> float:
        if len(self.first_half) > len(self.second_half):
            return -1 * self.first_half[0]
        elif len(self.second_half) > len(self.first_half):
            return self.second_half[0]

        return (-1 * self.first_half[0] + self.second_half[0]) / 2.0
        
        