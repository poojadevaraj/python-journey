# O(1) - Constant time
def get_first_element(arr):
    """Always takes same time regardless of input size"""
    return arr[0] if arr else None
# O(n) - Linear time
def find_element(arr, target):
    """Time grows linearly with input size"""
    for item in arr:
        if item == target:
            return True
    return False
# O(n²) - Quadratic time
def has_duplicate(arr):
    """Nested loops - time grows quadratically"""
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] == arr[j]:
                return True
    return False
# O(log n) - Logarithmic time
def binary_search_recursive(arr, target, left, right):
    """Cuts problem in half each time"""
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)
# O(n log n) - Linearithmic time
# merge_sort and quick_sort are examples