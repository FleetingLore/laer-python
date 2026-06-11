import numpy as np

print("NumPy version: " + str(np.__version__))

a = np.arange(15).reshape(3, 5)
print(a)

print("\n")
print("\n")

c = np.arange(12).reshape(3,4)
b = c > 4
print("b is a boolean with a's shape")
print(b)                                          # b is a boolean with a's shape

print("\n")
print("1d array with the selected elements")

print(c[b])                                       # 1d array with the selected elements
