T = int(input())

dy = [-1, 0, 1, 0]
dx = [0, -1, 0, 1]

for tc in range(1, T+1):
    N, P = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]

    my_list = []
    for y in range(N):
        for x in range(N):
            sum_v = 0
            sum_v += arr[y][x]
            for i in range(4):
                for j in range(1, P + 1):
                    ay = y + dy[i] * j
                    ax = x + dx[i] * j
                    if 0 <= ay < N and 0 <= ax < N:
                        sum_v += arr[ay][ax]
                        my_list.append(sum_v)

    print(f'#{tc} {max(my_list)}')

