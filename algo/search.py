#####　配列の線形探索　##########################################################

#入力:探索対象の配列,探索値
#出力:探索値が格納された要素番号（存在しない場合は-1を返す）
def linear_search_arr(arr,target):
    n = len(arr)

    for i in range(n):
        if arr[i] == target:
            return i

    return -1

#最悪計算量:O(n)
#平均計算量:O(n)
#最良計算量:O(1)

#####　classの線形探索　########################################################
#※tableはkey属性に基づいて昇順に整列されている必要があります。

#入力:探索対象のテーブル,探索値
#出力:探索値が格納された要素番号（存在しない場合は-1を返す）
def linear_search_class(table,target):
    pos = 0
    n = len(table)

    while pos < n and target != table[pos].key:
        pos += 1

    if pos < n:
        return pos
    else:
        return -1

#最悪計算量:O(n)
#平均計算量:O(n)
#最良計算量:O(1)

#####　配列の二分探索　##########################################################
#※配列は昇順に整列されている必要があります。

#入力:探索対象の配列,探索値
#出力:探索値が格納された要素番号（存在しない場合は-1を返す）
def binary_search_arr(arr,target):
    lo = 0
    hi = len(arr) - 1

    while lo <= hi:
        mid = (lo + hi) // 2

        if target > arr[mid]:
            lo = mid + 1
        elif target < arr[mid]:
            hi = mid - 1
        else:
            return mid
    return -1

#最悪計算量:O(logn)
#平均計算量:O(logn)
#最良計算量:O(1)

#####　classの二分探索　#########################################################
#※tableはkey属性に基づいて昇順に整列されている必要があります。

#入力:探索対象のテーブル,探索値
#出力:探索値が格納された要素番号（存在しない場合は-1を返す）
def binary_search_class(table,target):
    lo = 0
    hi = len(table) - 1

    while lo <= hi:
        mid = (lo + hi) // 2
        if target > table[mid].key:
            lo = mid + 1
        elif target < table[mid].key:
            hi = mid - 1
        else:
            return mid
    return -1

#最悪計算量:O(logn)
#平均計算量:O(logn)
#最良計算量:O(1)












