def task_manager_basic():
    """
    Базовая система управления задачами с приоритетами
    """
    high_priority_stack = []  # Стек для высокоприоритетных задач
    normal_priority_stack = []  # Стек для обычных задач

    print("=" * 60)
    print("🎯 СИСТЕМА УПРАВЛЕНИЯ ЗАДАЧАМИ")
    print("=" * 60)
    print("Доступные команды:")
    print("  add <задача> [high] - добавить задачу (high - высший приоритет)")
    print("  do                  - выполнить следующую задачу")
    print("  show                - показать все задачи")
    print("  stats               - показать статистику")
    print("  clear               - очистить все задачи")
    print("  exit                - выйти из программы")
    print("-" * 60)

    while True:
        try:
            command = input("\nВведите команду: ").strip().lower()

            if command == 'exit':
                print("👋 Завершение работы системы управления задачами...")
                break

            elif command.startswith('add'):
                # Добавление задачи
                parts = command.split(' ', 2)
                if len(parts) < 2:
                    print("❌ Ошибка: Укажите описание задачи!")
                    continue

                task_description = parts[1]
                is_high_priority = len(parts) > 2 and parts[2] == 'high'

                if is_high_priority:
                    high_priority_stack.append(task_description)
                    print(f"🚀 Добавлена ВЫСОКОПРИОРИТЕТНАЯ задача: '{task_description}'")
                else:
                    normal_priority_stack.append(task_description)
                    print(f"📝 Добавлена обычная задача: '{task_description}'")

                print_stats(high_priority_stack, normal_priority_stack)

            elif command == 'do':
                # Выполнение следующей задачи
                if high_priority_stack:
                    task = high_priority_stack.pop()
                    print(f"🎯 ВЫПОЛНЕНА ВЫСОКОПРИОРИТЕТНАЯ задача: '{task}'")
                elif normal_priority_stack:
                    task = normal_priority_stack.pop()
                    print(f"✅ Выполнена обычная задача: '{task}'")
                else:
                    print("📭 Нет задач для выполнения!")

                print_stats(high_priority_stack, normal_priority_stack)

            elif command == 'show':
                # Показать все задачи
                show_all_tasks(high_priority_stack, normal_priority_stack)

            elif command == 'stats':
                # Показать статистику
                print_stats(high_priority_stack, normal_priority_stack)

            elif command == 'clear':
                # Очистка всех задач
                high_priority_stack.clear()
                normal_priority_stack.clear()
                print("🗑️ Все задачи очищены")
                print_stats(high_priority_stack, normal_priority_stack)

            else:
                print("❌ Неизвестная команда! Введите 'help' для списка команд")

        except KeyboardInterrupt:
            print("\n👋 Принудительное завершение программы...")
            break
        except Exception as e:
            print(f"❌ Произошла ошибка: {e}")


def print_stats(high_stack, normal_stack):
    """Вывод статистики по задачам"""
    total_tasks = len(high_stack) + len(normal_stack)
    print(f"📊 Статистика: Высокий приоритет: {len(high_stack)}, "
          f"Обычный: {len(normal_stack)}, Всего: {total_tasks}")


def show_all_tasks(high_stack, normal_stack):
    """Отображение всех задач"""
    if not high_stack and not normal_stack:
        print("📭 Нет активных задач")
        return

    print("\n📋 АКТИВНЫЕ ЗАДАЧИ:")
    print("-" * 40)

    if high_stack:
        print("🚀 ВЫСОКИЙ ПРИОРИТЕТ (выполняются первыми):")
        for i, task in enumerate(reversed(high_stack), 1):
            print(f"   🔥 {i}. {task}")

    if normal_stack:
        print("\n📝 ОБЫЧНЫЙ ПРИОРИТЕТ:")
        for i, task in enumerate(reversed(normal_stack), 1):
            print(f"   ⚪ {i}. {task}")

if __name__ == "__main__":
    # Запуск базовой версии
    task_manager_basic()