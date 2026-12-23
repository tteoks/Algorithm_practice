from collections import deque


def bfs(graph, start):
    dist = [-1] * len(graph)
    q = deque()
    dist[start] = 0

    cnt = 1

    q.append(start)
    while q:
        print(f"[{cnt}] Queue: ", q)
        cur = q.popleft()
        for n in graph[cur]:
            if dist[n] == -1:
                dist[n] = dist[cur] + 1
                q.append(n)
    print("Dist: ", dist)


graph = [
    [],
    [2, 3],
    [1, 4],
    [1, 4],
    [2, 3, 5],
    [4]
]

bfs(graph, 1)
