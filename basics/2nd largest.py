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