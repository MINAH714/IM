# 블록의 무게 = 블록사용비용
# M1, M2 => 층수

T = int(input())

for tc in range(1, T+1):
    N, M1, M2 = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort(reverse=True)
    # 가장 무거운 숫자를 앞으로 보내기 위함

    count = []
    # 각 탑에서 사용할 갯수
    for i in range(1, M1 + 1):
        count.append(i)
    # M1 만큼의 숫자를 빈리스트에 추가하고
    for i in range(1, M2 + 1):
        count.append(i)
    # M2 만큼의 숫자를 빈 리스트에 추가

    count.sort()
    # 정렬을 해야 나중에 곱할때 가장 큰 무게와,
    # 가장 작은 숫자를 곱해 최솟값을 구할수 있음

    sum_v = 0
    for i in range(N):
        sum_v += arr[i] * count[i]

    print(f'#{tc} {sum_v}')

<<<<<<< HEAD

=======
>>>>>>> 09ce7d23021fee0c210ecb9cb9e09825b7e895f3
# T = int(input())
#
# for tc in range(1, T + 1):
#
#     n, m1, m2 = map(int, input().split())
#
#     arr = list(map(int, input().split()))
#
#     arr.sort()
#     cnt = 0
#     for i in range(1, max(m1, m2) + 1):
#         if i <= m1:
#             cnt += i * arr.pop()
#
#         if i <= m2:
#             cnt += i * arr.pop()
#     print(f'#{tc}', cnt)
