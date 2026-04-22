N = int(input())
arr = [list(map(int, input().split())) for _ in range(N)]
K = int(input())

dy = [-1, -1, 1, 1]
dx = [-1, 1, 1, -1]

my_list = []
for y in range(N):
    for x in range(N):
        sum_v = 0
        for i in range(4):
            for j in range(1, K+1):
                ay = dy[i] * j + y
                ax = dx[i] * j + x

                if 0 <= ay < N and 0 <= ax < N:
                    sum_v += arr[ay][ax]

        my_list.append(sum_v)

print(max(my_list))