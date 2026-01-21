import numpy as np

a = np.array([1, 2, 3, 4, 5], dtype='int8')
b = np.array([[1, 2, 3, 4, 5, 6, 7], [8, 9, 10, 11, 12, 13, 14]])

print(a)
print(a.ndim)
print(a.dtype)
print(a.shape)
print(f"a.itemsize(#bytes): {a.itemsize}")
print(f"a.itemscount: {a.size}")
print(f"a.totalmemorysize: {a.size * a.itemsize} == {a.nbytes}")
print(b)
print(b.ndim)
print(b.dtype)
print(b.shape)
print(f"b.itemsize(#bytes): {b.itemsize}")
print(f"b.itemscount: {b.size}")
print(f"b.totalmemorysize: {b.size * b.itemsize} == {b.nbytes}")

# Access specific element
print(b[1, 5])
print(b[1, -2])
# Specific row
print(b[0, :])
# First column
print(b[:, 0])
# [start:end:step]
print(a[1:-1:2])
print(b[0, 1:-1:2])
print(b[1, 1:-1:2])

# Update array element
b[1, 5] = 20
print(b[1, 5])
# Update series of elements
b[:, 2] = 5
print(b)
# Update series of elements with different values
b[:, 2] = [1, 2]
print(b)

# 3d Arrays
c = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])
print(c)
print(c[0, 0, 0])
print(c[:, 0, 0])
print(c[0, :, 0])
print(c[0, 0, :])
print(c[:, 1, :])
# Replace
c[:, 1, :] = [[9, 9], [8, 8]]
print(c)

# Initialize array with zero values
d = np.zeros(5)
print(d)
d = np.zeros((3, 5))
print(d)
d = np.zeros((2, 3, 3))
print(d)
d = np.zeros((2, 3, 3, 2))
print('________________________________')
print(d)

d = np.ones((4, 2, 2), dtype='int32')
print(d)

d = np.full((3, 2), 99, dtype='float32')
print(d)

e = np.full_like(d, 5)
print(e)

r = np.random.rand(4, 2)
print(r)
r = np.random.random_sample(d.shape)
print(r)

r = np.random.randint(7, size=(2, 3))
print(r)

r = np.random.randint(5, 10, size=(2, 3))
print(r)

i = np.identity(3)
print(i)

print("_______")
a = np.ones((5, 5), dtype='int32')
a[1:4, 1:4] = 0
a[2, 2] = 9
print(a)

# Copying an array
a = np.array([1, 2, 3])
print(a)
b = a.copy()
b[0] = 100
print("*** Use copy() ***")
print(a)
print(b)

print("*** Mathematics ***")
a = np.array([1, 2, 3, 4])
a *= 2
print(a)
b = np.array([1, 2, 3, 4])
b **= 2
print(b)

d = np.array([0., 90., 180., 270., 360.])
r = np.radians(d)
print(np.sin(r))
print(np.cos(r))

a = np.array([2, 1, 0, 4])
b = np.array([4, 5, 2, 3])
print(a * b)

print("*** Linear Algebra ***")
a = np.full([3, 4], 3)
b = np.full([4, 5], 2)
print(np.matmul(a, b))

print("***Statistics***")
c = np.array([1, 4, 5, 2, 1, 0])
print(c)
print(f"mean: {np.mean(c)}")
print(f"meadian: {np.median(c)}")

print("*** NB. axis=0, min of each column, axis=1, min of each row")
c = np.array([[1, 5, 7], [4, 2, 6]])
print(f"min: {np.min(c)}")
print(f"min(axis:0): {np.min(c, axis=0)}")
print(f"min(axis:1): {np.min(c, axis=1)}")

c = np.array([[1, 4, 5], [2, 1, 0]])
print(c)
print(f"mean: {np.mean(c)}")
print(f"meadian: {np.median(c)}")
print(f"sum: {np.sum(c)}")
print(f"sum(axis:0): {np.sum(c, axis=0)}")
print(f"sum(axis:1): {np.sum(c, axis=1)}")

print("*** Rearrange Arrays ***")
a = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])
print(a.reshape(4, 2))
a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])
print(np.vstack([a, b]))

print("Load data from file")
a = np.genfromtxt('src/numpy/data.txt', delimiter=',')
a.astype('int32')
print(a)

print("*** Boolean masking and Advanced masking ***")
print(a > 5)
print(a[a == 5])
print(np.any(a > 5, axis=0))
print(np.any(a > 5, axis=1))
print(f"> 5 & < 8: {(a > 5) & (a < 8)}, end")

a = np.array([1, 2, 3, 4, 5, 6, 7, 8])
print(a[[1, 3, 5]])

print("\n*** IMPORTANT ***\n")
a = np.genfromtxt('src/numpy/data2.txt', delimiter=',')
print(a)
print(a[3:5, 0:2])
print(a[[0, 1, 2, 3], [1, 2, 3, 4]])
print(a[[0, 4, 5], 3:])

fruits = ['orange', 'apple', 'banana']
res = [fruit.upper() for fruit in fruits]
print(res)
