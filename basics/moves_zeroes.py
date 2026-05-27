n = int(input("Enter size of an array: "))

arr = list(map(int, input("Enter array elements: ").split()))

count = 0

for i in range(n):
    if arr[i] != 0:
        arr[count] = arr[i]
        count += 1

while count < n:
    arr[count] = 0
    count += 1

print("Array after moving zeroes to end:")
print(*arr)