from collections import deque
import heapq

graph = {
    'A': [('B',1), ('C',4)],
    'B': [('D',2), ('E',5)],
    'C': [('F',1)],
    'D': [],
    'E': [('F',1)],
    'F': []
}

def bfs(start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor, _ in graph[node]:
                queue.append(neighbor)

def dfs(node, visited=None):

    if visited is None:
        visited = set()

    print(node, end=" ")
    visited.add(node)

    for neighbor, _ in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited)

def ucs(start, goal):

    pq = [(0, start)]
    visited = set()

    while pq:
        cost, node = heapq.heappop(pq)

        if node == goal:
            return cost

        if node not in visited:
            visited.add(node)

            for neighbor, weight in graph[node]:
                heapq.heappush(pq, (cost + weight, neighbor))