T = int(input())

for tc in range(1, T+1):
    N, K = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort()
    max_players = 0
    for i in range(N):
        for j in range(i, N):
            # 앞에서 뽑힌 한명의 선수 뒷 선수를 뽑기 위함
            if arr[j] - arr[i] <= K:
                # 두선수의 실력차이가 K 이하
                max_players = max(max_players, j - i + 1)

            else:
                break

    print(f'#{tc} {max_players}')
