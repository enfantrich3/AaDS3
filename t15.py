with open('input.txt', 'r') as fileInput:
    n, m = map(int, fileInput.readline().split())
    garden = []
    for i in range(n):
        garden.append(list(fileInput.readline().strip()))
    qx, qy, L = map(int, fileInput.readline().split())
    qx -= 1
    qy -= 1
    heroes = []
    for i in range(4):
        x, y, p = map(int, fileInput.readline().split())
        heroes.append((x - 1, y - 1, p))

dist = [[-1 for j in range(m)] for i in range(n)]
queue = [(qx, qy)]
dist[qx][qy] = 0
head = 0
dx = [-1, 1, 0, 0]
dy = [0, 0, -1, 1]

while head < len(queue):
    x, y = queue[head]
    head += 1
    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i]
        if 0 <= nx < n and 0 <= ny < m and dist[nx][ny] == -1 and garden[nx][ny] == '0':
            dist[nx][ny] = dist[x][y] + 1
            queue.append((nx, ny))

total = 0
for i in range(len(heroes)):
    x, y, p = heroes[i]
    if garden[x][y] == '0' and dist[x][y] != -1 and dist[x][y] <= L:
        total += p

with open('output.txt', 'w') as fileOutput:
    fileOutput.write(str(total))