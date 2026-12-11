def insertion_sort(arr: list) -> list:
    """
    Sorts an array using the Insertion Sort algorithm.
    Time Complexity: O(n^2) worst/average, O(n) best.
    Space Complexity: O(1).
    """
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


if __name__ == "__main__":
    sample_data = [12, 11, 13, 5, 6]
    print("Original array:", sample_data)
    sorted_data = insertion_sort(sample_data.copy())
    print("Sorted array:", sorted_data)
