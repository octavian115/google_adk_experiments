def merge_sort(arr: list) -> list:
    """
    Sorts an array using the Merge Sort algorithm.
    Time Complexity: O(n log n).
    Space Complexity: O(n).
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    merged = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


if __name__ == "__main__":
    sample_data = [38, 27, 43, 3, 9, 82, 10]
    print("Original array:", sample_data)
    sorted_data = merge_sort(sample_data.copy())
    print("Sorted array:", sorted_data)
