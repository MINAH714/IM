T = int(input())  # 테스트 케이스 개수 입력

for tc in range(1, T + 1):  # 각 테스트 케이스 반복
    N = int(input())  # 지도 크기 입력 (N x N)
    arr = [list(map(int, input().split())) for _ in range(N)]  # 지도 높이 정보 입력

    dx = [-1, 1, 0, 0]  # 상, 하 이동 (행 변화)
    dy = [0, 0, -1, 1]  # 좌, 우 이동 (열 변화)

    ans = 0  # 가장 긴 등산로 길이 저장

    for i in range(N):  # 모든 행 탐색
        for j in range(N):  # 모든 열 탐색
            x, y = i, j  # 시작 위치 설정
            cnt = 1  # 시작점 포함이므로 길이 1부터 시작

            while True:  # 더 이상 이동 못할 때까지 반복
                min_v = 101  # 현재 위치에서 갈 수 있는 가장 낮은 높이 (최대 높이 100이라 101로 설정)
                nx, ny = -1, -1  # 다음 이동 위치 초기화 (없으면 -1 유지)

                for d in range(4):  # 4방향 탐색
                    tx, ty = x + dx[d], y + dy[d]  # 다음 위치 좌표 계산

                    if 0 <= tx < N and 0 <= ty < N:  # 지도 범위 안인지 확인
                        if arr[tx][ty] < arr[x][y] and arr[tx][ty] < min_v:
                            # 현재보다 낮으면서, 그 중에서도 가장 낮은 값이면
                            min_v = arr[tx][ty]  # 최소값 갱신
                            nx, ny = tx, ty  # 이동할 좌표 저장

                if nx == -1:  # 이동할 곳이 없으면
                    break  # 종료

                x, y = nx, ny  # 위치 이동
                cnt += 1  # 이동했으므로 길이 증가

            ans = max(ans, cnt)  # 최대 길이 갱신

    print(f'#{tc} {ans}')  # 결과 출력