# N: N x N 배열
# N x N 배열은 N + 1의 범위임
#
# 중계기 =2 인 지점
# 중계기의 통신 범위 : 반지름 R 이상의 정수
#
# 5 <= N <=10
#
# 좌측 상단 좌표(0, 0) -> 좌표를 이용하기
#
# 중계기의 통신범위가 최대이더라도, 모든집이 포함되어야함
#
# 집과 중계기의 좌표가 각각 (hy, hx), (y, x)일 경우
# 집과 중계기간 거리 D
# D^2 = (hy - y)^2 + (hx - x)^2
# D의 제곱이 반지름 R의 제곱보다 작거나 같을 경우, 중계기의 통신 범위에 포함

T = int(input())

for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N + 1)]
    homes = []

    for y in range(N + 1):
        for x in range(N + 1):
            if arr[y][x] == 1:
                homes.append((y, x))

            if arr[y][x] == 2:
                sy, sx = y, x

    M = len(homes)
    D = 1

    while True:
        cnt = 0

        for i in range(M):
            hy, hx = homes[i]
            if D**2 >= (hy - sy)**2 + (hx - sx)**2:
                cnt += 1
                continue
            else:
                D += 1

        if cnt == M:
            break

    print(f'#{tc} {D}')











