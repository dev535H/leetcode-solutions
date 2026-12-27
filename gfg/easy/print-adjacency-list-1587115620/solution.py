class Solution:
    def printGraph(self, V: int, edges: list[list[int]]) -> list[list[int]]:

        arr = [[] for i in range(V)]

        for i in edges:
            src = i[0]
            des = i[1]

            arr[src].append(des)
            arr[des].append(src)
        for i in range(V):
            arr[i].sort()

        return arr