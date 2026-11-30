class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ans=0
        row=len(grid)
        col=len(grid[0])
        directions=[(0,1),(0,-1),(1,0),(-1,0)]
        def dfs(i,j):
            for r,c in directions:
                nr,nc=r+i,c+j
                if 0<=nr<row and 0<=nc<col and grid[nr][nc]=="1":
                    grid[nr][nc]="0"
                    dfs(nr,nc)
        for i in range(row):
            for j in range(col):
                if grid[i][j]=="1":
                    grid[i][j]="0"
                    dfs(i,j)
                    ans+=1
        return ans
                        
