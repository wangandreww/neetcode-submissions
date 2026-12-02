class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ##run multi bfs

        row = len(grid)
        col = len(grid[0])
        time = 0
        fresh = 0 

        ##keep track of all bad bananas 

        rotten = deque()

        for i in range(row):
            for j in range(col):

                if grid[i][j] == 2:
                    rotten.append([i,j])
                if grid[i][j] == 1:
                    fresh +=1 

        directions = [[1,0] , [-1,0] , [0,1] , [0,-1]]

        while rotten and fresh > 0:
            for _ in range(len(rotten)):
                currow,curcol = rotten.popleft()

                for r,c in directions:
                    nr = currow + r
                    nc = curcol + c
                    if 0 <= nr < row and 0 <= nc < col and grid[nr][nc] == 1:
                        grid[currow + r][curcol + c] = 2 
                        rotten.append([currow + r,curcol + c])
                        fresh -= 1

            time += 1 
            
            

        return time if fresh == 0 else -1 

            

        
        

        

