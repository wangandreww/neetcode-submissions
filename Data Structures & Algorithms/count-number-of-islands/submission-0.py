class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        directions = [[1,0], [-1,0], [0,1], [0,-1]]

        rows = len(grid)
        cols = len(grid[0])

        count = 0 


        def dfs(r,c):

            if (r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == "0"):
                return

            grid[r][c] = "0" ##to mark as visited 

            for dc,dr in directions:
                dfs(r+dr,c+dc)

            

            

            
            


        for i in range(rows):
            for j in range(cols):

                if grid[i][j] == "1":
                    ##run dfs for all direction?
                    dfs(i,j)
                
                    count += 1

        return count


            





        