T = int(input())


for i in range(1, T+1):
    N = int(input())
    arr = list(map(int, input().split()))

for tc in range(1, T + 1):
    N = int(input())
    arr = list(map(int, input().split()))

    current = [0] * (N + 1)
    cnt = 0
    for i in range(1, N + 1):
        if current[i] != arr[i - 1]:
            cnt += 1
            # 끈건 키고, 킨건 끈다
            for j in range(i, N + 1, i):
                current[j] = 1 - current[j]
                # if arr[j] == 0:
                #     arr[j] = 1
                # else:
                #     arr[j] = 0

    print(f'#{tc} {cnt}')