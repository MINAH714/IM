T = int(input())

for tc in range(1, T+1):
    N = int(input())
    pascal = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(0, i):
            if j == 0 or j == i:
                pascal[i][j] = 1

            else:
                pascal[i][j] = pascal[i - 1][j - 1] + pascal[i - 1][j]

    print(f"#{tc}")
    print(*(pascal[i][:i+1]))