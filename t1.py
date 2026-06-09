with open('input.txt', 'r') as fileInput:
    n, m = map(int, fileInput.readline().split())
    graph = [[] for i in range(n + 1)]
    for i in range(m):
        a, b = map(int, fileInput.readline().split())
        graph[a].append(b)
        graph[b].append(a)
    u, v = map(int, fileInput.readline().split())

used = [False for i in range(n + 1)]
queue = [u]
used[u] = True
found = False

while queue:
    cur = queue.pop(0)
    if cur == v:
        found = True
        break
    for i in range(len(graph[cur])):
        to = graph[cur][i]
        if not used[to]:
            used[to] = True
            queue.append(to)

with open('output.txt', 'w') as fileOutput:
    fileOutput.write('1' if found else '0')