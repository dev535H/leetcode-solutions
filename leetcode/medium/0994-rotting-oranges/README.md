# Rotting Oranges

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

You are given an `m x n` `grid` where each cell can have one of three values:

- `0` representing an empty cell,
- `1` representing a fresh orange, or
- `2` representing a rotten orange.

Every minute, any fresh orange that is **4-directionally adjacent** to a rotten orange becomes rotten.

Return *the minimum number of minutes that must elapse until no cell has a fresh orange*. If *this is impossible, return* `-1`.

 

Original
Python
 **Example 1:** 

```
Input: grid = [[2,1,1],[1,1,0],[0,1,1]]
Output: 4

```

 **Example 2:** 

```
Input: grid = [[2,1,1],[0,1,1],[1,0,1]]
Output: -1
Explanation: The orange in the bottom left corner (row 2, column 0) is never rotten, because rotting only happens 4-directionally.

```

 **Example 3:** 

```
Input: grid = [[0,2]]
Output: 0
Explanation: Since there are already no fresh oranges at minute 0, the answer is just 0.

```

 

 **Constraints:** 

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 10`
- `grid[i][j]` is `0`, `1`, or `2`.

## Solution

**Language:** Python  
**Runtime:** 8 ms (beats 21.22%)  
**Memory:** 11.9 MB (beats 94.21%)  
**Submitted:** 2026-12-31T06:43:49.452Z  

```py
class Solution(object):
    def orangesRotting(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m=len(grid)
        n=len(grid[0])
        q=deque()
        fresh=0
        time=0
        x=[-1,1,0,0]
        y=[0,0,-1,1]
        def valid(i,j,m,n):
            if i<0 or i>=m or j<0 or j>=n:
                return False
            return True
        for i in range(m):
            for j in range(n):
                if grid[i][j]==2:
                    q.append([i,j])
                    grid[i][j]=-1
                elif grid[i][j]==1:
                    fresh+=1
        while q and fresh>0:
            time+=1
            s=len(q)
            while(s>0):
                s-=1
                num=q.popleft()
                i=num[0]
                j=num[1]
                for k in range(4):
                    row=i+x[k]
                    col=j+y[k]
                    if valid(row,col,m,n) and grid[row][col]==1:
                        q.append([row,col]) 
                        grid[row][col]=-1
                        fresh-=1
        if fresh>0:
            return -1
        return time

```

---

[View on LeetCode](https://leetcode.com/problems/rotting-oranges/)