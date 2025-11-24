def stack_simulation():
    """
    Базовая программа для моделирования работы стека
    """
    stack = []  # Инициализируем пустой стек

    print("=" * 50)
    print("🎯 СИМУЛЯТОР СТЕКА")
    print("=" * 50)
    print("Доступные команды:")
    print("  push <число> - добавить число в стек")
    print("  pop          - удалить верхний элемент")
    print("  peek         - посмотреть верхний элемент")
    print("  show         - показать весь стек")
    print("  size         - показать размер стека")
    print("  clear        - очистить стек")
    print("  exit         - выйти из программы")
    print("-" * 50)

    while True:
        try:
            command = input("\nВведите команду: ").strip().lower()

            if command == 'exit':
                print("👋 Завершение работы программы...")
                break

            elif command.startswith('push'):
                # Добавление элемента в стек
                parts = command.split()
                if len(parts) < 2:
                    print("❌ Ошибка: Укажите число для добавления!")
                    continue

                try:
                    number = float(parts[1])
                    stack.append(number)
                    print(f"✅ Число {number} добавлено в стек")
                    print(f"📊 Размер стека: {len(stack)}")
                except ValueError:
                    print("❌ Ошибка: Введите корректное число!")

            elif command == 'pop':
                # Удаление верхнего элемента
                if not stack:
                    print("❌ Ошибка: Стек пуст!")
                else:
                    popped = stack.pop()
                    print(f"✅ Удален элемент: {popped}")
                    print(f"📊 Размер стека: {len(stack)}")

            elif command == 'peek':
                # Просмотр верхнего элемента
                if not stack:
                    print("❌ Ошибка: Стек пуст!")
                else:
                    top_element = stack[-1]
                    print(f"🔝 Верхний элемент: {top_element}")

            elif command == 'show':
                # Показать весь стек
                if not stack:
                    print("📭 Стек пуст")
                else:
                    print("📋 Содержимое стека (сверху вниз):")
                    for i, item in enumerate(reversed(stack), 1):
                        print(f"  {i:2d}. {item}")

            elif command == 'size':
                # Показать размер стека
                print(f"📊 Размер стека: {len(stack)}")

            elif command == 'clear':
                # Очистка стека
                stack.clear()
                print("🗑️ Стек очищен")

            else:
                print("❌ Неизвестная команда! Введите 'help' для списка команд")

        except KeyboardInterrupt:
            print("\n👋 Принудительное завершение программы...")
            break
        except Exception as e:
            print(f"❌ Произошла ошибка: {e}")

if __name__ == "__main__":
    stack_simulation()