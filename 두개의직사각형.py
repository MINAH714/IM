T = int(input())

for tc in range(1, T + 1):
    x1, y1, x2, y2 = map(int, input().split())
    x3, y3, x4, y4 = map(int, input().split())

    if x2 < x3 or x4 < x1 or y2 < y3 or y4 < y1:
        result = 4

    elif (x2 == x3 and y2 == y3) or (x2 == x3 and y1 == y4) or (x1 == x4 and y2 == y3) or (x1 == x4 and y1 == y4):
        result = 3

    elif x2 == x3 or x1 == x4 or y2 == y3 or y1 == y4:
        result = 2

    else:
        result = 1

    print(f'#{tc} {result}')

#     arr = [[0]*1000 for _ in range(1000)]
#     result = 0
#
# # 3번
#     if (x2 == x3 and y2 == y3) or (x2 == x3 and y1 == y4) or (x1 == x4 and y1 == y4):
#         result = 3
# # 2번
#     elif x2 == x3 or y1 == y4 or y2 == y3 or x1 == x4:
#           result = 2
#
#     else:
#         for x in range(x1, x2):
#             for y in range(y1, y2):
#                 arr[x][y] = 1
#
#
#         for x in range(x3, x4):
#             for y in range(y3, y4):
#                 if arr[x][y] == 0:
#                     arr[x][y] = 1
#                 elif arr[x][y] == 1:
#                     arr[x][y] = 2
#
#
#         find = False
#         for i in range(1001):
#             if find:
#                 break
#             for j in range(1001):
#                 if arr[i][j] == 2:
#                     result = 1
#                     find = True
#                     break
#
#     if result == 0:
#         result = 4
#     print(f'#{tc}', result)

        # find = False
        # for i in range(1001):
        #     if fine:
        #         for j in range(1001):
        #
        #             find = False
        #
        #             for i in range(1001):
        #                 if find:
        #                     break
        #                 for j in range(1001):
        #                     if arr[i][j] == 2:
        #                         print(1)
        #                         find = True
        #                         break