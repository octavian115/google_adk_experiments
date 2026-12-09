def counting_sort(arr: list) -> list:
    """
    Sorts an array of non-negative integers using Counting Sort.
    Time Complexity: O(n + k) where k is the max value.
    Space Complexity: O(k).
    """
    if not arr:
        return arr

    max_val = max(arr)
    min_val = min(arr)
    range_of_elements = max_val - min_val + 1

    count = [0] * range_of_elements
    output = [0] * len(arr)

    for num in arr:
        count[num - min_val] += 1

    for i in range(1, len(count)):
        count[i] += count[i - 1]

    for i in range(len(arr) - 1, -1, -1):
        output[count[arr[i] - min_val] - 1] = arr[i]
        count[arr[i] - min_val] -= 1

    return output


if __name__ == "__main__":
    sample_data = [4, 2, 2, 8, 3, 3, 1]
    print("Original array:", sample_data)
    sorted_data = counting_sort(sample_data.copy())
    print("Sorted array:", sorted_data)
