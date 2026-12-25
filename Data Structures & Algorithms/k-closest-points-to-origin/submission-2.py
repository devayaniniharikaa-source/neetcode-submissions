class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minheap=[]
        for i in range(len(points)):
            x=points[i][0]
            y=points[i][1]
            dist=x**2+y**2
            heapq.heappush(minheap,[dist,x,y])
        res=[]
        for _ in range(k):
            dist,x,y=heapq.heappop(minheap)
            res.append([x,y])
        return res
        

