#####　配列の線形探索　##########################################################

#入力:探索対象の配列,探索値
#出力:探索地が格納された要素番号（存在しない場合は-1を返す）
def linear_search_arr(arr,target):
    n = len(arr)

    for i in range(n):
        if arr[i] == target:
            return i

    return -1

#計算量:探索,削除 → O(n),挿入　→ O(1)

#################################################################################


    
    


def binary_search(arr, target):
    lo = 0
    hi = len(arr) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1
