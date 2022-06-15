"""
Given a reference of a node in a connected undirected graph.

Return a deep copy (clone) of the graph.

Each node in the graph contains a value (int) and a list (List[Node]) of its neighbors.
"""

def cloneGraph(self, root: 'Node') -> 'Node':
    visited = {}
    if root:
        self.dfs(root, visited)
    
    return visited.get(root, None)
        
    
def dfs(self, node, visited):
    if node not in visited:
        visited[node] = type(node)(node.val)
        for neighbor in node.neighbors:
            self.dfs(neighbor, visited)
        
        visited[node].neighbors = [
            visited[neighbor] for neighbor in node.neighbors
        ]
    
    return node