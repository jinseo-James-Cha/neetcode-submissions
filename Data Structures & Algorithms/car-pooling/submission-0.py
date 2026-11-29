class Solution:
    def carPooling(self, trips: List[List[int]], capacity: int) -> bool:
        trips.sort(key=lambda t: t[1])

        min_heap = [] # end, pass
        curr_passenger = 0
        for numPass, start, end in trips:
            while min_heap and min_heap[0][0] <= start:
                curr_passenger -= heapq.heappop(min_heap)[1]
            
            curr_passenger += numPass
            if curr_passenger > capacity:
                return False
            
            heapq.heappush(min_heap, [end, numPass])
        
        return True


        