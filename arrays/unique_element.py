from collections import Counter

n = int(input("Enter size of array: "))
arr = list(map(int, input("Enter array elements: ").split()))

freq = Counter(arr)
for num,count in freq.items():
    if count == 1:
        print(num)
