"""
Assessment 3.7: Sorting Algorithms
Sorting method: Bubble Sort
Run in PyCharm: right-click this file > Run 'sorting_name'
"""

FULL_NAME = "James Herbias"   # change this to your full name


def make_array(full_name):
    """Keep letters only (symbols/spaces excluded) and discard duplicates."""
    result = []
    for ch in full_name.upper():
        if ch.isalpha() and ch not in result:
            result.append(ch)
    return result


def bubble_sort(arr):
    """Return a sorted copy (A to Z) using Bubble Sort."""
    data = arr.copy()
    n = len(data)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if data[j] > data[j + 1]:
                data[j], data[j + 1] = data[j + 1], data[j]
                swapped = True
        if not swapped:
            break
    return data


def main():
    unsorted_array = make_array(FULL_NAME)
    sorted_array = bubble_sort(unsorted_array)

    print("Full Name :", FULL_NAME)
    print("Unsorted  :", unsorted_array)
    print("Sorted    :", sorted_array)


if __name__ == "__main__":
    main()
