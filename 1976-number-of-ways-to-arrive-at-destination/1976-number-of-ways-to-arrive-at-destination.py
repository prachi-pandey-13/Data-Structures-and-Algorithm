import sys
import heapq
class Solution:
    def countPaths(self, n: int, roads: list[list[int]]) -> int:
        adj_list = [[] for _ in range(n)]
        MOD = 10**9+7
        for u, v, w in roads:
            adj_list[u].append([v,w])
            adj_list[v].append([u,w])
        ways = [0 for _ in range(n)]
        distance = [sys.maxsize for _ in range(n)]
        priority_queue = []
        priority_queue.append([0,0])
        distance[0] = 0
        ways[0] = 1
        while len(priority_queue) != 0:
            dist, node = heapq.heappop(priority_queue) 
            for adjNode, w in adj_list[node]:
                new_dist = dist + w
                if new_dist < distance[adjNode]:
                    distance[adjNode] = new_dist
                    ways[adjNode] = ways[node]
                    heapq.heappush(priority_queue, [new_dist, adjNode])
                elif new_dist == distance[adjNode]:
                    ways[adjNode] = (ways[adjNode] + ways[node]) % MOD
        return ways[n-1] % MOD
