"""
There are a total of numCourses courses you have to take, labeled 
from 0 to `numCourses - 1`. 
You are given an array `prerequisites` where prerequisites[i] = [ai, bi] 
indicates that you must take course bi first if you want to take course ai.

For example, the pair [0, 1], indicates that to take course 0 you have to 
first take course 1.
Return true if you can finish all courses. Otherwise, return false.
"""

from collections import deque, defaultdict
def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
    """
        Time: O(V+E)
        Space: O(V+E)

        Topological Sort
    """

    # construct graph
    graph = defaultdict(set)
    prereqs_needed = defaultdict(int)
    
    #link each prereq to all courses it unlocks
    for course, prereq in prerequisites:
        graph[prereq].add(course)
        prereqs_needed[course] += 1
    
    # init vars
    completed = set()
    available = collections.deque() #courses with no remaining prereqs
    
    # find courses with no prereqs
    for course in range(numCourses):
        if not prereqs_needed[course]:
            available.append(course)
            
    # 1. complete available courses with no prereqs
    # 2. remove completed course as prereq for other courses
    # 3. add new courses to queue if they have no more prereqs
    while available:
        prereq = available.popleft()
        completed.add(prereq)
        for course in graph[prereq]:
            prereqs_needed[course] -= 1
            if not prereqs_needed[course]:
                available.append(course)
    
    return len(completed) == numCourses

# class Solution:
#     def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
#         """
#             Time: O(V+E)
#             Space: O(V+E)
#         """
#         #create adjacency list
#         adj_list = {i: set() for i in range(numCourses)}
#         for course, prereq in prerequisites:
#             adj_list[course].add(prereq)
        
#         for course in range(numCourses):
#             stack = set() #set of currently visisting nodes of the recursive stack
#             completable = self.complete(course, adj_list, stack)
#             if not completable:
#                 break
        
#         return completable
    
#     def complete(self, course, adj_list, stack):
#         completable = True
#         stack.add(course)
#         while len(adj_list[course]) and completable:
#             prereq = adj_list[course].pop()
#             if prereq in stack:
#                 completable = False
#             elif len(adj_list[prereq]):
#                 completable = self.complete(prereq, adj_list, stack)
#         stack.remove(course)
#         return completable