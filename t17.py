with open('input.txt', 'r') as fileInput:
    n, m = map(int, fileInput.readline().split())
    graph = [[] for i in range(n)]
    for i in range(m):
        a, b = map(int, fileInput.readline().split())
        graph[a - 1].append((b - 1, 0))
        graph[b - 1].append((a - 1, 1))

def floydWarshall(graph, n):
    INF = 10**9
    dist = [[INF for j in range(n)] for i in range(n)]
    for i in range(n):
        dist[i][i] = 0
    for i in range(n):
        for j in range(len(graph[i])):
            to, w = graph[i][j]
            if w < dist[i][to]:
                dist[i][to] = w
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

def canWeakConnected(dist, n, k):
    for i in range(n):
        for j in range(n):
            if i != j and dist[i][j] > k:
                return False
    return True

dist = floydWarshall(graph, n)
left = 0
right = n
while left < right:
    mid = (left + right) // 2
    if canWeakConnected(dist, n, mid):
        right = mid
    else:
        left = mid + 1

with open('output.txt', 'w') as fileOutput:
    fileOutput.write(str(left))