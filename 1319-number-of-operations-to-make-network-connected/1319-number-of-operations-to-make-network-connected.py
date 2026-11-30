class DisjointSet:
    def __init__(self,n):
        self.parent = list(range(n))
        self.rank = [0]*n
    def findParent(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.findParent(self.parent[x])
        return self.parent[x]
    def union(self, u, v):
        pu = self.findParent(u)
        pv = self.findParent(v)
        if pu == pv:
            return True
        if self.rank[pu] < self.rank[pv]:
            self.parent[pu] = pv
        elif self.rank[pu] > self.rank[pv]:
            self.parent[pv] = pu
        else:
            self.parent[pv] = pu
            self.rank[pu] += 1
        return False
class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        ds = DisjointSet(n)
        extra_edges = 0
        for u, v in connections:
            if ds.union(u,v):
                extra_edges += 1
        components = 0
        for i in range(n):
            if ds.findParent(i) == i:
                components += 1
        if extra_edges >= components-1:
            return components-1 
        return -1