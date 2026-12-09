def bubble_sort(arr: list) -> list:
    """
    Sorts an array using the Bubble Sort algorithm.
    Time Complexity: O(n^2) worst/average, O(n) best.
    Space Complexity: O(1).
    """
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    sample_data = [64, 34, 25, 12, 22, 11, 90]
    print("Original array:", sample_data)
    sorted_data = bubble_sort(sample_data.copy())
    print("Sorted array:", sorted_data)
