from modules import sets, graphs, matrices


def show_menu():
    print("\n--- MIND HUNTER ---")
    print("1. SET MASTER")
    print("2. LOGIC MASTER")
    print("3. GRAPH MASTER")
    print("4. MATRIX MASTER")
    print("0. EXIT")


def main():
    actions = {
        "1": sets.run,
        "3": graphs.run,
        "4": matrices.run,
    }

    while True:
        show_menu()
        choice = input("Выберите пункт: ").strip()

        if choice == "0":
            print("Выход из программы.")
            break
        elif choice == "2":
            print("Раздел LOGIC MASTER не подключён.")
        elif choice in actions:
            try:
                actions[choice]()
            except Exception as e:
                print(f"Ошибка: {e}. Попробуйте снова.")
        else:
            print("Некорректный ввод! Введите число от 0 до 5.")


if __name__ == "__main__":
    main()
