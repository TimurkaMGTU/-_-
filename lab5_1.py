import numpy as np
a1 = np.arange(12, 43)
print("Задание 1", a1)
a2 = np.zeros(12) #какие еще можно предеать параметры
a2[4] = 1
print("Задание 2",a2)

a3 = np.arange(0,9).reshape(3,3) #как называется такое выражение
print("Задание 3")
print(a3)

a4 = np.array([1,2,0,0,4,0])
print("Задание",a4[a4>=2])

a5_1= np.arange(15).reshape(5,3)
a5_2= np.arange(15).reshape(3,5)
print("Задание 5",np.dot(a5_1,a5_2))

a6 = np.ones((10, 10))
a6[0] = a6[9] = a6[:, 9] = a6[:, 0] = 0
print("Задание 6")
print(a6)

a7 = np.sort(np.random.randint(0, 100, 10)) #каким методом сортирует sort
print("Задание 7",a7)


a9 = np.random.randint(0,10,3)
norma9 = np.linalg.norm(a9)
print("Задание 9")
print(a9)
print(a9/norma9)


'''n10 = int(input())
an10 = np.full(5, n10)
apr10= np.random.randint(0, 100, 5)
a10 = apr10-an10
min10 = np.argmin(np.abs(a10))
print(apr10, apr10[min10])'''

n11 = int(input())
k11 = int(input())
mat11 = np.random.randint(0,20,k11)
print(np.sort(mat11, kind="quicksort")[-n11:])
print(mat11)#создать матрицу 1000 на 1000 чтобы она заполнялась вещ числами о -5 до 5 и отсортировать ее всеми возможнными типами осртировак котоыре умеет сорт от - к + так и наоборот и вывести время на печать