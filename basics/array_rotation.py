

n = int(input("Enter size of array: "))
arr = list(map(int, input("Enter array elements: ").split()))

k = int(input("Enter number of rotations: "))


k = k % n


clockwise = arr[-k:] + arr[:-k]
anticlockwise = arr[k:] + arr[:k]

print("Clockwise Rotation:", clockwise)
print("Anticlockwise Rotation:", anticlockwise)