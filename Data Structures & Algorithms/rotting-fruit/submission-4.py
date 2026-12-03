class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        fresh=0
        queue=collections.deque()
        row=len(grid)
        col=len(grid[0])
        time=0
        for i in range(row):
            for j in range(col):
                if grid[i][j]==1:
                    fresh+=1
                if grid[i][j]==2:
                    queue.append((i,j))
        if fresh==0:
            return 0
        while queue:
            lev=len(queue)
            time+=1
            for i in range(lev):
                r,c=queue.popleft()
                for dr,dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                    nr,nc=r+dr,c+dc
                    if 0<=nr<row and 0<=nc<col and grid[nr][nc]==1:
                        queue.append((nr,nc))
                        fresh-=1
                        grid[nr][nc]=2
                        if fresh==0:
                            return time
        return -1
                        
            

