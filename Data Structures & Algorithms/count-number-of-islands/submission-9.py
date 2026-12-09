class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        rtotal, ctotal = len(grid), len(grid[0])
        islands = 0

        def bfs(r,c):
            q=deque()
            grid[r][c]="0"
            q.append((r,c))
            while q:
                row,col=q.popleft()
                for rdir, cdir in directions:
                    newrow,newcol=row+rdir,col+cdir
                    if(newrow<0 or newcol<0 or newrow>=rtotal or newcol>=ctotal or grid[newrow][newcol]=="0"):
                        continue
                    q.append((newrow,newcol))
                    grid[newrow][newcol] = "0"

        for r in range(rtotal):
            for c in range(ctotal):
                if grid[r][c] == "1":
                    islands += 1
                    bfs(r,c)
        return islands