with open('input.txt', 'r') as fileInput:
    lines = []
    for line in fileInput:
        line = line.strip()
        if line and line != '*****':
            lines.append(line)

if lines:
    n = int(lines[0])
    procIndex = {}
    graph = [[] for i in range(n)]

    lineIdx = 1
    for i in range(n):
        if lineIdx < len(lines):
            name = lines[lineIdx]
            procIndex[name] = i
            lineIdx += 1

            k = int(lines[lineIdx])
            lineIdx += 1
            for j in range(k):
                value = lines[lineIdx]
                graph[i].append(value)
                lineIdx += 1

    for i in range(n):
        newList = []
        for j in range(len(graph[i])):
            name = graph[i][j]
            if name in procIndex:
                newList.append(procIndex[name])
        graph[i] = newList

    def dfs(v, used, found, start):
        used[v] = True
        for i in range(len(graph[v])):
            to = graph[v][i]
            if to == start:
                found[0] = True
            if not used[to]:
                dfs(to, used, found, start)

    result = []
    for start in range(n):
        used = [False for i in range(n)]
        found = [False]
        dfs(start, used, found, start)
        if found[0]:
            result.append('YES')
        else:
            result.append('NO')

    with open('output.txt', 'w') as fileOutput:
        for i in range(len(result)):
            fileOutput.write(result[i] + '\n')