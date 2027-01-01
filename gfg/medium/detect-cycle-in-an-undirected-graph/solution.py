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
