T = int(input())

for tc in range(1, T+1):
    N, M1, M2 = map(int, input().split())
    arr = list(map(int, input().split()))

    arr.sort(reverse=True)

    cnt = []

    for i in range(1, M1+1):
        cnt.append(i)

    for i in range(1, M2+1):
        cnt.append(i)

    cnt.sort()

    sum_v = 0
    for i in range(N):
        sum_v += arr[i] * cnt[i]

    print(f'#{tc} {sum_v}')