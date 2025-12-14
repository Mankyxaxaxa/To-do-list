# Вспомогательные функции для загрузки книг из файла и записи в файл
def load_tasks():
    """Загружает задачи из файла"""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            tasks = file.readlines()
        return [task.strip() for task in tasks]
    except FileNotFoundError:
        return []
def save_tasks(tasks):
    """Сохраняет задачи в файл"""
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")
def show_tasks(tasks):
    """Показывает список задач"""
    if not tasks:
        print("Список задач пуст!")
        return
    print("\nСПИСОК ЗАДАЧ:")
    print("-" * 30)
    for i, task in enumerate(tasks, 1):
        if task.startswith("[X] "):
            status = "✓"
            task_text = task[4:]
        else:
            status = " "
            task_text = task
        print(f"{i}. [{status}] {task_text}")
FILE_NAME = "tasks.txt"
tasks = load_tasks()
while True: 
    print("\nГлавное меню:") 
    print("1 — Списки задач: ") 
    print("2 — Добавьте новую задачу:") 
    print("3 — Отметить задачу выполненной: ") 
    print ("4 — Удалить задачу: ")
    print("5 — Выйти: ")
    choice = input("Ваш выбор: ")
    if choice == "1":
        if not tasks:
            print("Список задач пуст!")
        else:
            show_tasks(tasks)
    elif choice == "2":
        """Добавляет новую задачу"""
        task = input("Введите новую задачу: ")
        if task.strip():
            tasks.append(task.strip())
            save_tasks(tasks)
            print("Задача добавлена!")
        else:
            print("Задача не может быть пустой!")
    elif choice == "3":
        """Отмечает задачу выполненной"""
        if not tasks:
            print("Список задач пуст!")
        else:
            show_tasks(tasks)
            try:
                task_num = int(input("\nВведите номер задачи для отметки: "))
                if 1 <= task_num <= len(tasks):
                    if not tasks[task_num-1].startswith("[X] "):
                        tasks[task_num-1] = "[X] " + tasks[task_num-1]
                        save_tasks(tasks)
                        print("Задача отмечена выполненной!")
                    else:
                        print("Эта задача уже выполнена!")
                else:
                    print("Неверный номер задачи!")
            except ValueError:
                print("Введите число!")
    elif choice == "4":
        """Удаляет задачу"""
        if not tasks:
            print("Список задач пуст!")
        else:
            show_tasks(tasks)
            try:
                task_num = int(input("\nВведите номер задачи для удаления: "))
                if 1 <= task_num <= len(tasks):
                    deleted_task = tasks.pop(task_num-1)
                    save_tasks(tasks)
                    print(f"Задача '{deleted_task.replace('[X] ', '')}' удалена!")
                else:
                    print("Неверный номер задачи!")
            except ValueError:
                print("Введите число!")
    elif choice == "5":
        print("До свидания! Ваши задачи сохранены.")
        break
    else:
        print("Неправильный номер пункта меню.")