"""
Given an m x n 2D binary grid grid which represents a 
map of '1's (land) and '0's (water), return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands 
horizontally or vertically. 
You may assume all four edges of the grid are all surrounded by water.

Alternative in-place solution: https://leetcode.com/problems/number-of-islands/discuss/56340/Python-Simple-DFS-Solution
"""


class Solution:
    
    def numIslands(self, grid: List[List[str]]) -> int:
        w, h = len(grid[0]), len(grid)
        visited = [[0 for _ in range(w)] for _ in range(h)]
        
        islands = 0
        for row in range(h):
            for col in range(w):
                if not visited[row][col] and grid[row][col] == '1':
                    self.search(row, col, grid, visited)
                
                    islands += 1
        
        return islands
                    
        
    
    def search(self, y, x, grid, visited):
        """
            Performs dfs from a point finding all neighboring 1s
        """
        if not visited[y][x]:
            adj = []
            visited[y][x] = 1

            #up
            if y>0:
                adj.append((y-1, x))

            #down
            if y+1<len(grid):
                adj.append((y+1, x))

            #left
            if x>0:
                adj.append((y, x-1))

            #right
            if x+1<len(grid[0]):
                adj.append((y, x+1))

            for i in range(len(adj)):
                y, x = adj[i]
                
                if not visited[y][x]:
                    if grid[y][x] == '1':
                        self.search(y, x, grid, visited)
                    else:
                        visited[y][x] = 1 #visit each point at most once