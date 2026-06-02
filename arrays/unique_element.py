from collections import Counter

n = int(input("Enter size of array: "))
arr = list(map(int, input("Enter array elements: ").split()))

freq = Counter(arr)

found = False

for num, count in freq.items():
    print(num, "occurs", count, "time(s)")

    if count == 1:
        found = True
        print("Unique element:", num)

if not found:
    print(-1)