with open('input.txt', 'r') as fileInput:
    n, m = map(int, fileInput.readline().split())
    order = []
    used = [False for i in range(n)]
    graph, graphRev = [[] for i in range(n)], [[] for i in range(n)]
    for i in range(m):
        a, b = map(int, fileInput.readline().split())
        graph[a - 1].append(b - 1)
        graphRev[b - 1].append(a - 1)

def dfsFirst(v):
    used[v] = True
    for i in range(len(graph[v])):
        if not used[graph[v][i]]:
            dfsFirst(graph[v][i])
    order.append(v)

def dfsSecond(v):
    used[v] = True
    for i in range(len(graphRev[v])):
        if not used[graphRev[v][i]]:
            dfsSecond(graphRev[v][i])

for i in range(n):
    if not used[i]:
        dfsFirst(i)

used = [False for i in range(n)]
components = 0
for i in range(n):
    v = order[n - 1 - i]
    if not used[v]:
        components += 1
        dfsSecond(v)

with open('output.txt', 'w') as fileOutput:
    fileOutput.write(str(components))