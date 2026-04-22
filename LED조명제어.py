T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input().split()))

    current = [0] * (N + 1)
    cnt = 0
    for i in range(1, N + 1):
        if current[i] != arr[i-1]:
            cnt += 1

            for j in range(i, N + 1, i):
                current[j] = 1 - current[j]

    print(f'#{tc} {cnt}')