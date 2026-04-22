T = int(input())

for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)]
    max_v = float('-inf')
    cnt = 0
    for y1 in range(N):
        for x1 in range(N):
            for y2 in range(y1 + 1, N):
                for x2 in range(x1, N):
                    if arr[y1][x1] == arr[y2][x2]:
                        area = (x2 - x1 + 1) * (y2 - y1 + 1)

                        if area > max_v:
                            max_v = area
                            cnt = 1
                        elif area == max_v:
                            cnt += 1

    print(f'#{tc} {cnt}')

