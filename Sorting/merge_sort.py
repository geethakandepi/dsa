def merge(l, h, m, ar):
    i = l
    j = m + 1
    b = []

    # Merge the two sorted halves
    while i <= m and j <= h:
        if ar[i] <= ar[j]:
            b.append(ar[i])
            i += 1
        else:
            b.append(ar[j])
            j += 1

    # Copy remaining elements from left half
    while i <= m:
        b.append(ar[i])
        i += 1

    # Copy remaining elements from right half
    while j <= h:
        b.append(ar[j])
        j += 1

    # Copy merged elements back to original array
    p = l
    for x in range(len(b)):
        ar[p] = b[x]
        p += 1


def ms(l, h, ar):
    if l < h:
        m = (l + h) // 2

        ms(l, m, ar)
        ms(m + 1, h, ar)

        merge(l, h, m, ar)
        #T print every iteration
        print(ar)
# Driver code
ar = [5, 2, 8, 1, 9, 3]

ms(0, len(ar) - 1, ar)

print("Sorted array:", ar)