"""
There is an m x n rectangular island that borders both the 
Pacific Ocean and Atlantic Ocean. 
The Pacific Ocean touches the island's left and top edges, 
and the Atlantic Ocean touches the island's right and bottom edges.

The island is partitioned into a grid of square cells. 
You are given an m x n integer matrix heights where heights[r][c] 
represents the height above sea level of the cell at coordinate (r, c).

The island receives a lot of rain, and the rain water can flow to neighboring 
cells directly north, south, east, and west if the neighboring cell's height 
is less than or equal to the current cell's height. 
Water can flow from any cell adjacent to an ocean into the ocean.

Return a 2D list of grid coordinates result where 
result[i] = [ri, ci] denotes that rain water can flow from 
cell (ri, ci) to both the Pacific and Atlantic oceans.
"""

def pacificAtlantic(heights: List[List[int]]) -> List[List[int]]:
        """
            Time:  O(n)
            Space: O(n)
        """
        if not heights:
            return []
        
        def traverse(matrix, y, x, visited):
            if (y, x) not in visited:
                visited.add((y, x))

                for y_offset, x_offset in directions:
                    row, col = y + y_offset, x + x_offset #adjacent location
                    if (0<=row<rows
                        and 0<=col<cols
                        and matrix[y][x] <= matrix[row][col]):
                        traverse(matrix, row, col, visited)
                                
        rows, cols = len(heights), len(heights[0])
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        
        #dfs from oceans
        p_visited = set()
        a_visited = set()
        
        #traverse from vertical borders
        for row in range(rows):
            traverse(heights, row, 0,      p_visited) #from pacific
            traverse(heights, row, cols-1, a_visited) #from atlantic
        
        #traverse from horizontal borders
        for col in range(1, cols): #First and last column accounted for with vertical borders
            traverse(heights, 0,      col,   p_visited) #from pacific
            traverse(heights, rows-1, col-1, a_visited) #from atlantic
        
        return list(p_visited & a_visited)