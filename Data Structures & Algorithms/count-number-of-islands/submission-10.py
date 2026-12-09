class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS,COLS=len(grid),len(grid[0])
        dirs=[[-1,0],[1,0],[0,1],[0,-1]]
        visited=set()
        count=0

        def dfs(row,col):
            stack=[(row,col)]
            visited.add((row,col))
            while stack:
                r,c=stack.pop()
                for dr,dc in dirs:
                    newr,newc=r+dr,c+dc
                    if newr>=0 and newc>=0 and newr<ROWS and newc<COLS and grid[newr][newc]=="1" and (newr,newc) not in visited:
                        stack.append((newr,newc))
                        visited.add((newr,newc))


        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c]=="1" and (r,c) not in visited:
                    dfs(r,c)
                    count+=1

        return count