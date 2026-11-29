import sys
class Solution:
    def findCheapestPrice(self, n: int, flights: list[list[int]], src: int, dst: int, k: int) -> int:
        min_cost = [sys.maxsize for _ in range(n)]
        adj_list = [[] for _ in range(n)]
        for u,v,cost in flights:
            adj_list[u].append([v, cost])
        queue = deque()
        min_cost[src] = 0
        queue.append([0,src, 0]) #step, node, dist
        while len(queue) != 0:
            step, node, cost = queue.popleft()
            for adjNode, price in adj_list[node]:
                new_cost = cost + price
                new_step = step + 1
                if new_cost < min_cost[adjNode]:
                    if new_step == k+1:
                        if adjNode != dst:
                            continue
                    min_cost[adjNode] = new_cost
                    new_step = step + 1
                    queue.append([new_step, adjNode, new_cost])
        if min_cost[dst] == sys.maxsize:
            return -1
        return min_cost[dst]

