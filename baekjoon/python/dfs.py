
def dfs(graph, v, visited):
    visited[v] = True
    print("Visit: ", v)

    for n in graph[v]:
        if not visited[n]:
            dfs(graph, n, visited)

graph = [
    [],
    [2, 3],
    [1, 4, 5],
    [1],
    [2],
    [2]
]


visited = [False] * len(graph)
print(visited)
dfs(graph, 1, visited)
