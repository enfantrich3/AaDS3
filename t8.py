with open('input.txt', 'r') as fileInput:
    n, m = map(int, fileInput.readline().split())
    graph = [[] for i in range(n + 1)]
    for i in range(m):
        a, b, w = map(int, fileInput.readline().split())
        graph[a].append((b, w))
    u, v = map(int, fileInput.readline().split())

INF = 10**18
dist = [INF for i in range(n + 1)]
used = [False for i in range(n + 1)]
dist[u] = 0

for i in range(n):
    minDist = INF
    cur = -1
    for j in range(1, n + 1):
        if not used[j] and dist[j] < minDist:
            minDist = dist[j]
            cur = j
    if cur == -1 or cur == v:
        break
    used[cur] = True
    for to, w in graph[cur]:
        if dist[cur] + w < dist[to]:
            dist[to] = dist[cur] + w

with open('output.txt', 'w') as fileOutput:
    if dist[v] == INF:
        fileOutput.write('-1')
    else:
        fileOutput.write(str(dist[v]))