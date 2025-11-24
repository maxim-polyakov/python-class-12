def queue_simulation():
    queue = []  # Инициализируем пустую очередь

    print("=" * 50)
    print("🎯 СИМУЛЯТОР ОЧЕРЕДИ")
    print("=" * 50)
    print("Доступные команды:")
    print("  enqueue <число> - добавить число в конец очереди")
    print("  dequeue         - обслужить первый элемент")
    print("  front           - посмотреть первый элемент")
    print("  show            - показать всю очередь")
    print("  size            - показать размер очереди")
    print("  clear           - очистить очередь")
    print("  exit            - выйти из программы")
    print("-" * 50)

    while True:
        try:
            command = input("\nВведите команду: ").strip().lower()

            if command == 'exit':
                print("👋 Завершение работы программы...")
                break

            elif command.startswith('enqueue'):
                # Добавление элемента в конец очереди
                parts = command.split()
                if len(parts) < 2:
                    print("❌ Ошибка: Укажите число для добавления!")
                    continue

                try:
                    number = float(parts[1])
                    queue.append(number)
                    print(f"✅ Число {number} добавлено в очередь")
                    print(f"📊 Размер очереди: {len(queue)}")
                    visualize_queue_basic(queue)
                except ValueError:
                    print("❌ Ошибка: Введите корректное число!")

            elif command == 'dequeue':
                # Обслуживание первого элемента
                if not queue:
                    print("❌ Ошибка: Очередь пуста!")
                else:
                    served = queue.pop(0)
                    print(f"✅ Обслужен элемент: {served}")
                    print(f"📊 Размер очереди: {len(queue)}")
                    visualize_queue_basic(queue)

            elif command == 'front':
                # Просмотр первого элемента
                if not queue:
                    print("❌ Ошибка: Очередь пуста!")
                else:
                    first_element = queue[0]
                    print(f"🔝 Первый элемент: {first_element}")

            elif command == 'show':
                # Показать всю очередь
                if not queue:
                    print("📭 Очередь пуста")
                else:
                    print("📋 Содержимое очереди (первый → последний):")
                    for i, item in enumerate(queue, 1):
                        print(f"  {i:2d}. {item}")
                    visualize_queue_basic(queue)

            elif command == 'size':
                # Показать размер очереди
                print(f"📊 Размер очереди: {len(queue)}")

            elif command == 'clear':
                # Очистка очереди
                queue.clear()
                print("🗑️ Очередь очищена")
                visualize_queue_basic(queue)

            else:
                print("❌ Неизвестная команда! Введите 'help' для списка команд")

        except KeyboardInterrupt:
            print("\n👋 Принудительное завершение программы...")
            break
        except Exception as e:
            print(f"❌ Произошла ошибка: {e}")


def visualize_queue_basic(queue):
    """Базовая визуализация очереди"""
    if not queue:
        return

    print("   🚶" + " → ".join(f"[{item}]" for item in queue) + "→ 🚪")

if __name__ == "__main__":
    # Запуск базовой версии
    queue_simulation()