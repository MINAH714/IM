# M개의 문제, N명의 학생
T = int(input())

for tc in range(1, T+1):
    N, M = map(int, input().split())
    correct = list(map(int, input().split()))

    max_v = float('-inf')
    min_v = float('inf')

    for i in range(N):
        answer = list(map(int, input().split()))
        score = [0] * M

        for j in range(M):
            if correct[j] == answer[j]:
                score[j] += 1

            if score[j-1] > 0 and score[j] > 0:
                score[j] = score[j-1] + 1

        sum_score = sum(score)

        if max_v < sum_score:
            max_v = sum_score
        if min_v > sum_score:
            min_v = sum_score


    print(f'#{tc} {max_v-min_v}')

