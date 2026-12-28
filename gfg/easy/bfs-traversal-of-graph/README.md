# BFS of Graph

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a connected undirected graph containing V vertices, represented by a 2-d adjacency list **adj[][]**, where each adj[i] represents the list of vertices connected to vertex i.

Perform a Breadth First Search (BFS) traversal starting from vertex 0, visiting vertices from left to right according to the given adjacency list, and return a list containing the BFS traversal of the graph. **Note** : Do traverse in the same order as they are in the given adjacency list.

 **Examples:** 

```
Input: adj[][] = [[2, 3, 1], [0], [0, 4], [0], [2]]

Output: [0, 2, 3, 1, 4]
Explanation: Starting from 0, the BFS traversal will follow these steps: 
Visit 0 → Output: 0 
Visit 2 (first neighbor of 0) → Output: 0, 2 
Visit 3 (next neighbor of 0) → Output: 0, 2, 3 
Visit 1 (next neighbor of 0) → Output: 0, 2, 3, 1
Visit 4 (neighbor of 2) → Final Output: 0, 2, 3, 1, 4
``` ```
Input: adj[][] = [[1, 2], [0, 2], [0, 1, 3, 4], [2], [2]]

Output: [0, 1, 2, 3, 4]
Explanation: Starting from 0, the BFS traversal proceeds as follows: 
Visit 0 → Output: 0 
Visit 1 (the first neighbor of 0) → Output: 0, 1 
Visit 2 (the next neighbor of 0) → Output: 0, 1, 2 
Visit 3 (the first neighbor of 2 that hasn't been visited yet) → Output: 0, 1, 2, 3 
Visit 4 (the next neighbor of 2) → Final Output: 0, 1, 2, 3, 4
```

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T05:43:05.298Z  

```py
class Solution:
    def bfs(self, adj: list[list[int]]) -> list[int]:
        # code here
        n=len(adj)
        res=[]
        q=deque()
        vis=[0]*n
        q.append(0)
        vis[0]=1
        while q:
            node=q.popleft()
            res.append(node)
            for i in range(len(adj[node])):
                neig=adj[node][i]
                if vis[neig]==0:
                    q.append(neig)
                    vis[neig]=1
        return res
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/bfs-traversal-of-graph/1)