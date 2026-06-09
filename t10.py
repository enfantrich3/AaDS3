with open('input.txt', 'r') as fileInput:
    n, m = map(int, fileInput.readline().split())
    graph = []
    for i in range(m):
        a, b, w = map(int, fileInput.readline().split())
        graph.append([a - 1, b - 1, w])
    start = int(fileInput.readline()) - 1

INF = 10**18
dist = [INF for i in range(n)]
dist[start] = 0

for i in range(n - 1):
    updated = False
    for j in range(len(graph)):
        a, b, w = graph[j]
        if dist[a] != INF and dist[a] + w < dist[b]:
            dist[b] = dist[a] + w
            updated = True
    if not updated:
        break

negative = [False for i in range(n)]
for i in range(n):
    for j in range(len(graph)):
        a, b, w = graph[j]
        if dist[a] != INF and dist[a] + w < dist[b]:
            dist[b] = dist[a] + w
            negative[b] = True
        if negative[a]:
            negative[b] = True

with open('output.txt', 'w') as fileOutput:
    for i in range(n):
        if dist[i] == INF:
            fileOutput.write('*\n')
        elif negative[i]:
            fileOutput.write('-\n')
        else:
            fileOutput.write(str(dist[i]) + '\n')