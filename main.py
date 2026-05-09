import func
from time import sleep

running = True
while running:
    func.init_db()
    print("""
1) Просмотреть весь список
2) Добавить задачу
3) Удалить задачу
q) Выход
""")
    inp = input("; ")

    if inp == "1":
        records = func.get_all_records()
        try:
            for row in records:
                print(f"ID {row["id"]}",
                         f"{row['title'].upper()}",
                        f"'{row['description']}'",
                      f"До {row['deadline']}", sep="\n")
        except TypeError:
            print("Задач в списке не найдено")
        sleep(0.3)

    if inp == "2":
        t = "\"q\" для отмены.\n"
        title = input(f"{t}Заголовок задачи: ")
        if title == "q":
            break
        description = input(f"{t}Описание: ")
        if description == "q":
            break
        deadline = input(f"{t}Крайний срок (YYYY-MM-DD): ")
        if deadline == "q":
            break
        a = func.add_record(title, description, deadline)
        print(f'Запись успешно добавлена: "{title.upper()}", ID: {a}')
        sleep(0.3)

    if inp == "3":
        t = "\"q\" для отмены.\n"
        task_id = input(f"{t}Введите ID задачи для удаления из списка: ")
        func.delete_record(task_id)
        print(f"ID {task_id} удалена.")
        sleep(0.3)

    if inp == "q":
        print("Остановка скрипта")
        running = False
