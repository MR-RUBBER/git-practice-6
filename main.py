from menu import show_main_menu, input_size, pause, show_create_menu
from matrix_ops import create_manual, create_auto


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