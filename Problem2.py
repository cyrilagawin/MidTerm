#!/usr/bin/env python
# coding: utf-8

# In[2]:


import numpy as np

# 1. Define the original data from the sensor table
d_vals = np.array([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
v_vals = np.array([2.85, 2.42, 2.08, 1.82, 1.61, 1.44, 1.30, 1.18, 1.08, 0.99])

# 2. Define Interpolation Functions
def linear_interpolate(x, x0, y0, x1, y1):
    """Calculates Linear Interpolation given two points."""
    return y0 + (y1 - y0) * (x - x0) / (x1 - x0)

def quadratic_interpolate(x, x0, y0, x1, y1, x2, y2):
    """Calculates Quadratic (Lagrange) Interpolation given three points."""
    L0 = ((x - x1) * (x - x2)) / ((x0 - x1) * (x0 - x2))
    L1 = ((x - x0) * (x - x2)) / ((x1 - x0) * (x1 - x2))
    L2 = ((x - x0) * (x - x1)) / ((x2 - x0) * (x2 - x1))
    return L0 * y0 + L1 * y1 + L2 * y2

# 3. Perform Calculations and Print Results
print("--- Voltage Estimates for d = 55 cm ---")
v55_linear = linear_interpolate(55, 50, 1.61, 60, 1.44)
print(f"Linear Interpolation:    V(55) = {v55_linear:.4f} V")

v55_quad = quadratic_interpolate(55, 40, 1.82, 50, 1.61, 60, 1.44)
print(f"Quadratic Interpolation: V(55) = {v55_quad:.4f} V")

print("\n--- Voltage Estimates for d = 94.5 cm ---")
v94_linear = linear_interpolate(94.5, 90, 1.08, 100, 0.99)
print(f"Linear Interpolation:    V(94.5) = {v94_linear:.4f} V")

v94_quad = quadratic_interpolate(94.5, 80, 1.18, 90, 1.08, 100, 0.99)
print(f"Quadratic Interpolation: V(94.5) = {v94_quad:.4f} V")


# In[ ]:




