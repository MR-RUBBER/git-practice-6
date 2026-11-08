import numpy as np


def create_manual(rows, cols):
    matrix = np.zeros((rows, cols), dtype=int)
    print("\nВведите элементы матрицы:")
    for i in range(rows):
        for j in range(cols):
            while True:
                try:
                    matrix[i, j] = int(input(f"  Элемент [{i}][{j}]: "))
                    break
                except ValueError:
                    print("  Ошибка: введите целое число.")
    return matrix


def create_auto(rows, cols):
    matrix = np.random.randint(0, 101, size=(rows, cols))
    print("\nМатрица заполнена случайными числами от 0 до 100.")
    return matrix