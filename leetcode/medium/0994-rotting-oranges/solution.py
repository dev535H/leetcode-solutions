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
