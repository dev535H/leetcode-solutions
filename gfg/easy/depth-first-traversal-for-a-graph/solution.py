class Solution:
    def dfs(self, adj: list[list[int]]) -> list[int]:
        # code here
        n=len(adj)
        res=[]
        node=0
        vis=[0]*n
        def dfss(adj,node,res,vis):
            res.append(node)
            vis[node]=1
            for i in range(len(adj[node])):
                nei=adj[node][i]
                if vis[nei]==0:
                    dfss(adj,nei,res,vis)
        dfss(adj,node,res,vis)
        return res