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
       
        
            
        