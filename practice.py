t = int(input())

for tc in range(1, t+1):
    n, k_max, k_min = map(int, input().split())
    arr = list(map(int, input().split()))
    arr.sort()

    my_list = []

    for i in range(n):
