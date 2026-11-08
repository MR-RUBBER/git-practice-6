from menu import show_main_menu, input_size, pause


def main():
    rows = cols = 0
    matrix = None

    while True:
        show_main_menu()
        choice = input("Выберите пункт: ").strip()

        if choice == "1":
            rows, cols = input_size()
            print(f"Размер задан: {rows} x {cols}")
        elif choice == "5":
            print("Выход.")
            break
        else:
            print("Этот пункт пока не реализован.")
        pause()


if __name__ == "__main__":
    main()