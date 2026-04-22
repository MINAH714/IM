T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    # 방 번호와 인덱스를 맞추기 위해 입력값 앞에 [0]을 임의로 붙입니다.
    # 이렇게 하면 P[2]는 2번 방의 왼쪽 목적지를 의미하게 됩니다.
    P = [0] + list(map(int, input().split()))

    # 1번 방에서 2번 방으로 가는 이동은 무조건 1회 발생하므로 1로 시작합니다.
    total_moves = 1

    # 2번 방부터 N-1번 방까지 순회하며 해당 방을 통과하는 비용을 더합니다.
    for i in range(2, N):
        current_room = i
        return_room = P[i]

        # 공식: (왼쪽으로 튕김 1회) + (다시 걸어오는 횟수) + (오른쪽으로 넘어감 1회)
        moves = 1 + (current_room - return_room) + 1
        total_moves += moves

    print(f'#{tc} {total_moves}')