class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        t=0
        heap=[]
        queue=collections.deque()
        count=[0]*26
        for i in tasks:
            count[ord(i)-ord("A")]+=1
        for i,c in enumerate(count):
            if c>0:
                heapq.heappush(heap,-c)
        while heap or queue:
            if not heap:
                t=queue[0][1]
            while queue and t>=queue[0][1]:
                i,_=queue.popleft()
                heapq.heappush(heap,-i)
            c=-heapq.heappop(heap)
            t+=1
            if c>1:
                queue.append((c-1,t+n))
        return t
                

        

        