def hasNegativeCycle(edges, n):
    for start in range(n):
        dist = [0 for i in range(n)]
        dist[start] = 0
        for i in range(n):
            for j in range(len(edges)):
                a, b, w = edges[j]
                if dist[a] + w < dist[b]:
                    dist[b] = dist[a] + w
        for j in range(len(edges)):
            a, b, w = edges[j]
            if dist[a] + w < dist[b]:
                return True
    return False

with open('input.txt', 'r') as fileInput:
    n, m = map(int, fileInput.readline().split())
    edges = []
    for i in range(m):
        a, b, w = map(int, fileInput.readline().split())
        edges.append([a - 1, b - 1, w])

with open('output.txt', 'w') as fileOutput:
    if hasNegativeCycle(edges, n):
        fileOutput.write('1')
    else:
        fileOutput.write('0')