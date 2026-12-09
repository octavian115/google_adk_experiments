def quick_sort(arr: list) -> list:
    """
    Sorts an array using the Quick Sort algorithm.
    Time Complexity: O(n log n) average, O(n^2) worst.
    Space Complexity: O(log n) stack space.
    """
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    sample_data = [10, 7, 8, 9, 1, 5]
    print("Original array:", sample_data)
    sorted_data = quick_sort(sample_data.copy())
    print("Sorted array:", sorted_data)
