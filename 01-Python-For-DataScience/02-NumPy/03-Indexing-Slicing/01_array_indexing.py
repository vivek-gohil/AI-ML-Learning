
import numpy as np

# ====================================
# 1. One Dimensional Indexing
# ====================================

numbers = np.array([10, 20, 30, 40, 50, 60, 70])

print("----- 1D INDEXING -----")

print("First Element:", numbers[0])
print("Last Element:", numbers[-1])
print("Third Element:", numbers[2])


# ====================================
# 2. One Dimensional Slicing
# ====================================

print("\n----- 1D SLICING -----")

print("First Three:", numbers[:3])
print("Last Three:", numbers[-3:])
print("Every Second Element:", numbers[::2])
print("Reverse Array:", numbers[::-1])


# ====================================
# 3. Two Dimensional Indexing
# ====================================

marks = np.array([
    [85, 90, 78],
    [88, 92, 80],
    [75, 85, 70],
    [90, 95, 88]
])

print("\n----- 2D INDEXING -----")

print("First Student:", marks[0])
print("First Subject:", marks[:, 0])
print("Second Student, Third Subject:", marks[1, 2])


# ====================================
# 4. Two Dimensional Slicing
# ====================================

print("\n----- 2D SLICING -----")

print("First Two Students:\n", marks[:2, :])
print("First Two Subjects:\n", marks[:, :2])
print("First Two Students, First Two Subjects:\n",
      marks[:2, :2])


# ====================================
# 5. Three Dimensional Indexing
# ====================================

scores = np.array([
    [
        [85, 90],
        [78, 82],
        [88, 91]
    ],
    [
        [92, 95],
        [80, 85],
        [89, 90]
    ]
])

print("\n----- 3D INDEXING -----")

print("First Class:\n", scores[0])
print("First Student:\n", scores[0, 0])
print("First Subject Score:", scores[0, 0, 0])
