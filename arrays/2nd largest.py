n = int(input("Enter Size of an array: "))

arr = list(map(int, input().split()))

maxi1 = -1
maxi2 = -1

for i in arr:
    if i > maxi1:
        maxi2 = maxi1
        maxi1 = i

    elif i > maxi2 and i != maxi1:
        maxi2 = i

print("2nd largest:", maxi2)


# n = int(input("Enter Size of an array: "))
#
# arr = list(map(int, input().split()))
#
# mini1 = float('inf')
# mini2 = float('inf')
#
# for i in arr:
#     if i < mini1:
#         mini2 = mini1
#         mini1 = i
#
#     elif i < mini2 and i != mini1:
#         mini2 = i
#
# print("2nd smallest:", mini2)
