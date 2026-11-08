from menu import show_main_menu, input_size, pause, show_create_menu
from matrix_ops import create_manual, create_auto
from menu import show_main_menu, input_size, pause, show_create_menu, show_functions_menu
from matrix_ops import create_manual, create_auto, func_6
from matrix_ops import func_21, func_22, func_3, func_17
def main():
    rows = cols = 0
    matrix = None

    while True:
        show_main_menu()
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            rows, cols = input_size()
            print(f"Размер задан: {rows} x {cols}")
        elif choice == "2":
            if rows == 0 or cols == 0:
                print("Сначала введите размер массива (пункт 1).")
            else:
                show_create_menu()
                sub = input("Выберите: ").strip()
                if sub == "1":
                    matrix = create_manual(rows, cols)
                elif sub == "2":
                    matrix = create_auto(rows, cols)
                elif choice == "3":
                    if matrix is None:
                        print("Массив ещё не создан.")
                elif choice == "4":
                    if matrix is None:
                        print("Сначала создайте массив (пункт 2).")
                    else:
                        show_functions_menu()
                        f = input("Выберите функцию: ").strip().lower()
                    if f == "a":
                        func_6(matrix)
                    elif f == "0":
                        pass
                    elif f == "b":
                        func_21(matrix)
                    elif f == "c":
                        func_22(matrix)
                    elif f == "d":
                        func_3(matrix)
                    elif f == "e":
                        matrix = func_17(matrix)

                    else:
                        print("Неверный выбор.")
                else:
                    print("\nТекущий массив:")
                    print(matrix)
        elif choice == "5":
            print("Выход.")
            break
        else:
            print("Этот пункт пока не реализован.")
        pause()


if __name__ == "__main__":
    main()