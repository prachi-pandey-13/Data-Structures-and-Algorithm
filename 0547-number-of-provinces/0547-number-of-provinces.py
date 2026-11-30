class DisjointSet:
    def __init__(self, n):
        self.rank = [0]*(n+1)
        self.parent = list(range(n+1))
    def findparent(self,x):
        if self.parent[x] != x:
            self.parent[x] = self.findparent(self.parent[x])
        return self.parent[x]
    def union(self, u, v):
        pu = self.findparent(u)
        pv = self.findparent(v)
        if pu == pv:
            return
        if self.rank[pu] < self.rank[pv]:
            self.parent[pu] = pv
        elif self.rank[pv] > self.rank[pu]:
            self.parent[pv] = pu
        else:
            self.parent[pv] = pu
            self.rank[pu] += 1

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        V = len(isConnected)
        ds = DisjointSet(V)
        for i in range(V):
            for j in range(V):
                if isConnected[i][j] == 1 and i != j:
                    ds.union(i, j)
        count = 0
        for i in range(V):
            if ds.findparent(i) == i:
                count += 1
        return count