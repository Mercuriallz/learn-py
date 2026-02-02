# data = [
#     {"Produk": "Laptop", "Penjualan": 120, "Harga": 10000000},
#     {"Produk": "HP", "Penjualan": 80, "Harga": 3000000},
#     {"Produk": "Tablet", "Penjualan": 60, "Harga": 2000000},
#     {"Produk": "Laptop", "Penjualan": 100, "Harga": 9500000},
#     {"Produk": "HP", "Penjualan": 90, "Harga": 3100000},
#     {"Produk": "Tablet", "Penjualan": 75, "Harga": 2500000},
#     {"Produk": "Laptop", "Penjualan": 110, "Harga": 10500000},
#     {"Produk": "HP", "Penjualan": 95, "Harga": 2900000}
# ]

# for item in data:
#     item["Pendapatan"] = item["Penjualan"] * item["Harga"]

# print(f"{'Produk':<10} {'Penjualan':<10} {'Harga':<10} {'Pendapatan'}")
# print("-" * 50)

# for item in data:
#     print(f"{item['Produk']:<10} {item['Penjualan']:<10} {item['Harga']:<10} {item['Pendapatan']}")

import numpy as np;

# print(np.zeros((2,3)))
# print(np.ones((3,3)))
# print(np.arange(0,10,2))
# print(np.linspace(0,1,5))

# a = np.array([10, 20, 30])
# b = np.array ([1, 2 , 3])

# print(a * b)
# print(a + b)
# print(a - b)
# print (a / b)
# print(a ** 2)

# arr = np.array([[1,2,3], [4,5,6]])
# print("Dimensi: ", arr.ndim)
# print("Shape: ", arr.shape)
# print("Ukuran: ", arr.size)
# print("Tipe Data: ", arr.dtype)

# data = np.array([5, 10 , 15, 20])
# print("Rata Rata", np.mean(data))
# print("Median: ", np.median(data))
# print("Standar Deviasi: ", np.std(data))
# print("Nilai max: ", np.max(data))
# print("Nilai min: ", np.min(data))

# a = np.array([[1, 2], [3, 4]])
# b = np. array ([[5,6], [7, 8]])

# print("Perkalian matriks: \n", np.dot(a, b))
# print("Transpose: \n", np.transpose(a.T))
# print("Determinan: ", np.linalg.det(a))
# print("Inverse: \n", np.linalg.inv(a))

# arr = np.array([10, 20, 30, 40, 50])

# print(arr[0])
# print(arr[-1])
# print(arr[1:4])

# mat = np.array([[1,2,3],[4,5,6],[7,8,9]])

# print(mat[0,2])
# print(mat[:, 1])
# print(mat[1,:])

arr = np.arange(1, 13)
print(arr.reshape(3,4))
print(arr.reshape(2,6))
print(arr.flatten())