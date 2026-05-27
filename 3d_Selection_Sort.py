"""
Practical 3D: Selection Sort Algorithm
Subject: Artificial Intelligence
Description: Implement the Selection Sort algorithm to sort an array
             in ascending order using greedy selection of minimum element.
"""

# ========================
#    Selection Sort
# ========================

arr = [64, 25, 12, 22, 11]

print("Selection Sort Algorithm")
print("=" * 30)
print("Original Array:", arr)

# Selection Sort
for i in range(len(arr)):

    min_index = i

    for j in range(i + 1, len(arr)):
        if arr[j] < arr[min_index]:
            min_index = j

    # Swap the found minimum with the first unsorted element
    arr[i], arr[min_index] = arr[min_index], arr[i]

print("Sorted Array:  ", arr)
