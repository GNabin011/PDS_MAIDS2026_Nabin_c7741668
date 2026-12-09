import numpy as np

#Task 1 Setup and  Basic Commands
a = np.array([2, 3, 4])
print(a)
print(a.dtype)
b = np.array([1.2, 3.5, 5.1])
print(b.dtype)

#Task 2 2D and Explicit types
c = np.array([[1, 2], [3, 4]], dtype=complex)
print(c)
print(c.ndim)
print(c.shape)
print(c.dtype)
print(c.itemsize)

#Task 3 Built in array generators
zeros = np.zeros((3, 4))
print(zeros)
ones = np.ones((2, 3), dtype=np.int16)
print(ones)
empty = np.empty((2,3))
print(empty)

#Task 4 arrange and linespace
print(np.arange(10, 30, 5))
print(np.linspace(0, 2, 9))

#Mini excercise

from numpy import pi
x = np.linspace(0, 2 * pi, 100)
y = np.sin(x)
print(y)

a = np.array([20, 30, 40, 50])
b = np.arange(4)
print(a)
print(b)

print(a - b)
print(b ** 2)
print(10 * np.sin(a))


#Matrix Multiplication
A = np.array([[1, 1], [0, 1]])
B = np.array([[2, 0], [3, 4]])
print(A * B)    # elementwise
print(A @ B)     # matrix product

b = np.arange(12).reshape(3, 4)
print(b)

#Task 7
print(b.sum(axis=0))   # axis= 0 -->column
print(b.min(axis=1))    # axis=1 -->row
print(b.cumsum(axis=1))


a = np.arange(10) ** 3
print(a)
print(a[2])
print(a[2:5])
print(a[:7:2])
print(a[::-1])
print(a[a > 100])

#Task 9
def f(x, y):
    return 10 * x + y
b = np.fromfunction(f, (5, 4), dtype=int)
print(b)
print(b[:, 1])
print(b[1:3, :])


a = np.floor(10 * np.random.random((3, 4)))
print(a)

print(a.shape)
print(a.ravel())
print(a.reshape(6, 2))
print(a.T)

print(np.vstack((a, a)))
print(np.hstack((a, a)))
print(np.hsplit(a, 2))

#Mini case study
sensor = np.array([
    [21.5, 22.1, 21.9],
    [20.9, 21.3, 21.0],
    [22.4, 22.8, 23.0]
])
mean_temp = np.mean(sensor, axis=1)   #Mean temperature per sensor
print(mean_temp)

max_temp = np.max(sensor)
print(max_temp)
min_temp = np.min(sensor)
print(min_temp)

normal_data = (sensor - np.min(sensor)) / (np.max(sensor) - np.min(sensor))
print(normal_data)

mean_sensor = np.mean(sensor)
print(mean_sensor)

result = sensor > mean_sensor
print(result)

data = np.random.randint(0, 100, size=(10, 5))
print(data)
column_mean= data.mean(axis=0)
print(column_mean)

zero_center = data - column_mean
print(zero_center)

std_dev = np.std(zero_center)
print(std_dev)
print(zero_center[zero_center > std_dev])