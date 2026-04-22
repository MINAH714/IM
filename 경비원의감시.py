T = int(input())

for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]

    dy = [-1, 0, 1, 0]
    dx = [0, -1, 0, 1]

    for y in range(N):
        for x in range(N):
            if arr[y][x] == 2:
                for k in range(4):
                    for n in range(1, N):
                        ny = dy[k] * n + y
                        nx = dx[k] * n + x
                        if 0 <= ny < N and 0 <= nx < N:
                            if arr[ny][nx] == 1:
                                break
                            arr[ny][nx] = '#'

    cnt = 0
    for y in range(N):
        for x in range(N):
            if arr[y][x] == 0:
                cnt += 1
    print(f'#{tc} {cnt}')
