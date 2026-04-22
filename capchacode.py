T = int(input())

for tc in range(1, T+1):
    N, K = map(int, input().split())
    sample = ''.join(input().split())
    # 문자열로 받음 find 함수를 쓰기위해
    passcode = ''.join(input().split())
    n = 0
    cnt = 0
    for i in passcode:
        if sample.find(i, n) != -1:
        # passcode 속 문자들을 sample이란 배열에서 찾음
        # find 함수는 값을 찾지 못할경우 -1 을 반환함
        # find는 해당 인덱스를 반환
        # find(값, 시작위치)
            cnt += 1
            n += sample.find(i)
            # n에서 값이 나온 인덱스를 더해줘야
            # 이미 나온 인덱스를 건너뛸수 있음

    if cnt == len(passcode):
        print(f'#{tc} 1')
    else:
        print(f'#{tc} 0')