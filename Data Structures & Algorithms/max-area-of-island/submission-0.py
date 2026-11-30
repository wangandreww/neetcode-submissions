class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        directions = [[1,0] , [-1,0], [0,1], [0,-1]]
        rows = len(grid)
        cols = len(grid[0])

        area = 0 

        ##when we find a 1, run dfs set dfs on node 
        ##set to 0 if we visit 

        def dfs(r,c) -> int:
    
            if (r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0):
                return 0

            size = 1
            grid[r][c] = 0
            for row_direction, col_direction in directions:

                size += dfs(row_direction + r,col_direction + c)

            return size




        for i in range(rows):
            for j in range(cols):

                if grid[i][j] == 1:
                    area = max(area, dfs(i,j))

            
        
        return area




