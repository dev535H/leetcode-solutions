# Number of Islands

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given an `m x n` 2D binary grid `grid` which represents a map of `'1'`s (land) and `'0'`s (water), return *the number of islands*.

An **island** is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

 

Original
Python
 **Example 1:** 

```
Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1

```

 **Example 2:** 

```
Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3

```

 

 **Constraints:** 

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 300`
- `grid[i][j]` is `'0'` or `'1'`.

## Solution

**Language:** Python  
**Runtime:** 287 ms (beats 11.14%)  
**Memory:** 29.4 MB (beats 26.10%)  
**Submitted:** 2026-12-30T07:05:49.180Z  

```py
class Solution(object):
    
    def numIslands(self, grid):
        """
        :type grid: List[List[str]]
        :rtype: int
        """
        m=len(grid)
        n=len(grid[0])
        vis=[[0 for j in range(n)]for i in range(m)]
        res=0
        
        def valid(row,col,m,n):
            if row<0 or row>=m or col<0 or col>=n:
                return False
            return True
        def dfss(a,i,j,vis,m,n):
            x=[-1,1,0,0]
            y=[0,0,-1,1]
            vis[i][j]=1
            for k in range(4):
                row=i+x[k]
                col=j+y[k]
                if valid(row,col,m,n) and vis[row][col]==0 and a[row][col]=="1":
                    dfss(a,row,col,vis,m,n)
            return
        for i in range(m):
            for j in range(n):
                if grid[i][j]=="1" and vis[i][j]==0:
                    dfss(grid,i,j,vis,m,n)
                    res+=1
        return res
       
        
            
        
```

---

[View on LeetCode](https://leetcode.com/problems/number-of-islands/)