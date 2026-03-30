#!/usr/bin/env python
# coding: utf-8

# In[3]:


import numpy as np

# 1. Define the augmented matrix (using dtype=float to allow decimal division)
M = np.array([
    [4,  2, -1,  3,  1, 15],
    [2,  5,  2, -1,  3, 21],
    [-1, 2,  6,  2, -2,  9],
    [3, -1,  2,  7,  1, 19],
    [1,  3, -2,  1,  8, 17]
], dtype=float)

print("Initial Augmented Matrix:")
print(np.round(M, 4))
print("-" * 50)

rows, cols = M.shape

# 2. Perform Forward Elimination (to reach Row Echelon Form)
print("\n--- Forward Elimination Steps ---")
for j in range(cols - 2): # Iterate through columns
    pivot_val = M[j, j]
    print(f"\nEliminating values below pivot in column {j+1} (Pivot = {pivot_val:.4f}):")

    for i in range(j + 1, rows): # Iterate through rows below the pivot
        target_val = M[i, j]
        if target_val != 0:
            factor = target_val / pivot_val
            # Perform the row operation: R_i = R_i - factor * R_pivot
            M[i, :] = M[i, :] - factor * M[j, :]
            print(f"  R{i+1} -> R{i+1} - ({factor:.4f}) * R{j+1}")

    print("Matrix after column step:")
    print(np.round(M, 4))

print("-" * 50)

# 3. Perform Back-Substitution to solve for w1, w2, w3, w4, w5
print("\n--- Back-Substitution ---")
w = np.zeros(5)

# Loop backwards from the last row to the first
for i in range(rows - 1, -1, -1):
    # Sum the known variables multiplied by their coefficients
    sum_val = sum(M[i, j] * w[j] for j in range(i + 1, cols - 1))

    # Solve for the current unknown
    w[i] = (M[i, cols - 1] - sum_val) / M[i, i]

    # Print the result
    print(f"w{i+1} = {w[i]:.4f}")


# In[ ]:





# In[ ]:





# In[ ]:




