def quicksort(arr):

    def sort(left, right):
        if left >= right:
            return

        pivot = arr[(left + right) // 2]
        i = left
        j = right

        while i <= j:
            while arr[i] < pivot:
                i += 1
            while arr[j] > pivot:
                j -= 1
            if i <= j:
                arr[i], arr[j] = arr[j], arr[i]
                i += 1
                j -= 1

        sort(left, j)
        sort(i, right)

    sort(0, len(arr) - 1)
    return arr
