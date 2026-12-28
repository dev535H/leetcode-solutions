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