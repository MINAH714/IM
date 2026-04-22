# 사원 N명
# 입사 5일 어학연수
# 3개의 분반(A, B, C)
# 분반 기준이 되는 점수 T1, T2
# T2이상: A반 // T2 > B반 >= T1 // T1 미만: C반

t = int(input())

for tc in range(1, t+1):
    n, k_min, k_max = map(int, input().split())
    arr = list(map(int, input().split()))

    my_list = [0] * 101

    for i in arr:
        my_list[i] += 1

    ans = -1

    for i in range(1, 101):
        for j in range(i + 1, 101):
            a = sum(my_list[j:])
            b = sum(my_list[i:j])
            c = sum(my_list[:i])

            if k_min <= a <= k_max and k_min <= b <= k_max and k_min <= c <= k_max:
                diff = max(a, b, c) - min(a, b, c)

                if ans == -1 or diff < ans:
                    ans = diff


    print(f'#{tc} {ans}')