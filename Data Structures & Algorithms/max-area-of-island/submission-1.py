class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ## if all 0 -> return 0
        ## if all 1 -> return area

        area = 0 
        rows = len(grid)
        cols = len(grid[0])

        ## loop through the grid
        ## if we find a 1 -> island + 1 -> run dfs if we find other ones set them to 0 since they will be connected to original 1
        ##dfs should keep track of area? 
        directions = [[1,0],[-1,0],[0,1],[0,-1]]

        def dfs(r,c):

            ##base case, or out of bounds
            if (r<0 or c<0 or r>=rows or c>= cols or grid[r][c] == 0):
                return 0
            
            grid[r][c] = 0
            size = 1 

            for dr, dc in directions: 
                new_row = r+dr
                new_col = c+dc

                size += dfs(new_row,new_col)

            return size

        for i in range(rows): 
            for j in range(cols): 
                if grid[i][j] == 1:
                    area = max(area,dfs(i,j))

        return area




