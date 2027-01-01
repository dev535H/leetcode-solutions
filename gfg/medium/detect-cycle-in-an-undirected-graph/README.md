# Undirected Graph Cycle

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an undirected graph with V   vertices numbered from 0   to V - 1 , represented by an adjacency list adj[][] , where adj[u] contains all vertices adjacent to vertex u, find if the graph contains a cycle.

Return true if the graph contains a cycle; otherwise, return false.

  Note: The graph may consist of multiple connected components.

 **Examples:** 

```
Input: adj[][] = [[1, 2], [0, 2], [0, 1, 3], [2]]
Output: true
Explanation: 

1 -> 2 -> 0 -> 1 is a cycle.

``` ```
Input: adj[][] = [[1], [0, 2], [1, 3], [2]]
Output: false
Explanation: 

No cycle in the graph.

```

## Solution

**Language:** Python  
**Runtime:** 0.16 s  
**Memory:** N/A  
**Submitted:** 2027-01-01T06:35:39.778Z  

```py
class Solution:
     def isCycle(self, adj: list) -> bool:
         n = len(adj)
         vis = [0] * n

         def dfss(node, parent):
             vis[node] = -1

             for i in range(len(adj[node])):
                 neig = adj[node][i]

                 if neig == parent:
                     continue

                 elif vis[neig] == 0:
                     if dfss(neig, node):
                         return True

                 elif vis[neig] == -1:
                     return True

             return False

         for i in range(n):
             if vis[i] == 0:
                 if dfss(i, -1):
                     return True

         return False

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/detect-cycle-in-an-undirected-graph/1)