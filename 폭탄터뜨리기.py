N, M = map(int, input().split())
K = int(input())
arr = [list(input()) for _ in range(N)]

dy = [-1, 0, 1, 0]
dx = [0, -1, 0, 1]

for y in range(N):
    for x in range(N):
        if arr[y][x] == '@':
            for i in range(4):
                for j in range(1, K + 1):
                    ay = y + dy[i] * j
                    ax = x + dx[i] * j
                    if 0 <= ay < N and 0 <= ax < N:
                        if arr[ay][ax] == '_':
                            arr[ay][ax] = '%'
                        elif arr[ay][ax] == '@':
                            break
            arr[y][x] = '%'

for a in arr:
    print(*a, sep = ' ')