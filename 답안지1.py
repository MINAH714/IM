t = int(input())

for tc in range(1, t+1):
    n, m = map(int, input().split())
    correct = list(map(int, input().split()))

    student = []

    for i in range(1, n + 1):
        answer = list(map(int, input().split()))
        score = [0] * m

        for j in range(m):
            if correct[j] == answer[j]:
                score[j] += 1

            if score[j] > 0 and score[j-1] > 0:
                score[j] = score[j-1] + 1

        student.append(sum(score))

    print(f'#{tc} {max(student)-min(student)}')

