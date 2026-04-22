T = int(input())

for tc in range(1, T+1):
    N, M = list(map(int, input().split()))
    # N: 학생수  M: 문제수
    correct = list(map(int, input().split()))
    # correct: 정답
    max_v = float('-inf')
    min_v = float('inf')

    for i in range(N):
        answer = list(map(int, input().split()))
        # correct: 학생들이 작성한 답
        score = [0] * M
        # 점수를 기록할 빈배열 생성
        for j in range(M):
            # 문제수만큼 배열을 돌면서
            if correct[j] == answer[j]:
                # 정답과 학생이 쓴 답이 일치하였을때
                score[j] += 1
                # 점수표 해당 인덱스에 1을 더해줌
            if score[j-1] > 0 and score[j] > 0:
                # 만약 이전 문제에서 점수를 얻고, 현재문제또한 정답이라 0이상이라면
                score[j] = score[j-1] + 1
                # 현재문제의 점수는 이전문제에 1을 더한값을 점수로 얻음

        sum_score = sum(score)
        # 문제에서 요하는 얻은 점수의 합
        if max_v < sum_score:
            max_v = sum_score
        if min_v > sum_score:
            min_v = sum_score

    print(f'{tc} {max_v-min_v}')
