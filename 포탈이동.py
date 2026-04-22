T = int(input())

for tc in range(1, T+1):
    N = int(input())
    arr = [0] + list(map(int, input().split()))
    # 인덱스와 방번호를 맞추기 위함

    idx = 1
    # 방번호가 1부터 시작, 따라서 인덱스도 1을 시작으로 부여
    cnt = 0

    while True:
        if arr[idx] != 0:  # 아래 ELSE 구문에서 1을 더해줌
            arr[idx], idx = 0, arr[idx]

            if idx > N:  # 인덱스가 배열을 넘으면 반복문 멈춤
                break
            cnt += 1

        else:
            idx += 1     # 첫번째 방일때를 위한 조건, 여기서 인덱스에 1을 더함으로써 위에 IF문으로 들어갈 수 있음
            if idx > N:
                break
            cnt += 1

    print(f'#{tc} {cnt}')
