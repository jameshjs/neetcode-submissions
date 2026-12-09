class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        rtotal, ctotal = len(grid), len(grid[0])
        islands = 0

        def dfs(r,c):
            if(r<0 or c<0 or r>=rtotal or c>=ctotal or grid[r][c]=="0"):
                return
            grid[r][c]="0"
            for rdir, cdir in directions:
                dfs(r+rdir, c+cdir)

        for r in range(rtotal):
            for c in range(ctotal):
                if grid[r][c] == "1":
                    islands += 1
                    dfs(r,c)
        return islands