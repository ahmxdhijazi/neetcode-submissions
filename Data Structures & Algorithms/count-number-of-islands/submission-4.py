class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
        def isValid(x,y):
            return x>= 0 and y >=0 and x<m and y <n
        def dfs(x, y):
            grid[x][y] = "0"
            # seen[x][y] == True
            for dx, dy in dirs:
                new_x, new_y = x+dx, y+dy
                if isValid(new_x, new_y) and grid[new_x][new_y] == "1":
                    print(new_x, new_y)
                    dfs(new_x, new_y)

        

        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1": # and not seen[i][j]:
                    res += 1
                    dfs(i, j)
        return res