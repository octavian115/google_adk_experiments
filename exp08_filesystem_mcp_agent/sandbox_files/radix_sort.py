def _counting_sort_for_radix(arr: list, exp: int) -> list:
    n = len(arr)
    output = [0] * n
    count = [0] * 10

    for i in range(n):
        index = arr[i] // exp
        count[index % 10] += 1

    for i in range(1, 10):
        count[i] += count[i - 1]

    for i in range(n - 1, -1, -1):
        index = arr[i] // exp
        output[count[index % 10] - 1] = arr[i]
        count[index % 10] -= 1

    return output


def radix_sort(arr: list) -> list:
    """
    Sorts an array of non-negative integers using Radix Sort.
    Time Complexity: O(d * (n + b)) where d is max digits.
    Space Complexity: O(n + b).
    """
    if not arr:
        return arr

    max_val = max(arr)
    exp = 1
    result = arr.copy()

    while max_val // exp > 0:
        result = _counting_sort_for_radix(result, exp)
        exp *= 10

    return result


if __name__ == "__main__":
    sample_data = [170, 45, 75, 90, 802, 24, 2, 66]
    print("Original array:", sample_data)
    sorted_data = radix_sort(sample_data.copy())
    print("Sorted array:", sorted_data)
