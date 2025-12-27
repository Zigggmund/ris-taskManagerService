import requests

BASE_URL = "http://localhost:8001/api/v1/tasks"


def get_all_tasks():
    response = requests.get(BASE_URL)
    if response.status_code == 200:
        tasks = response.json()
        if not tasks:
            print("Список задач пуст")
        else:
            for task in tasks:
                status = "Готово" if task["completed"] else "К выполнению"
                print(f'{task["id"]}. {task["name"]} [{status}]')
    else:
        print("Ошибка при получении списка задач")


def create_task():
    name = input("Введите название задачи: ").strip()

    if not name:
        print("Название задачи не может быть пустым")
        return

    response = requests.post(
        BASE_URL,
        json={"name": name}
    )

    if response.status_code == 201:
        task = response.json()
        print(f'Задача была создана: id = {task["id"]})')
    else:
        print("Ошибка при создании задачи")


def complete_task():
    task_id = input("Введите ID задачи: ")

    response = requests.get(f"{BASE_URL}/{task_id}")

    if response.status_code == 404:
        print("Задача не найдена")
        return

    task = response.json()
    task["completed"] = True

    response = requests.put(
        f"{BASE_URL}/{task_id}",
        json={
            "name": task["name"],
            "completed": True
        }
    )

    if response.status_code == 200:
        print("Задача отмечена как выполненная")
    else:
        print(response.text)
        print("Ошибка при обновлении задачи")


def main():
    while True:
        print("\nМеню:")
        print("1 — Создать задачу")
        print("2 — Отметить задачу как выполненную")
        print("3 — Показать все задачи")
        print("0 — Выход")

        choice = input("Выберите действие: ")

        if choice == "1":
            create_task()
        elif choice == "2":
            complete_task()
        elif choice == "3":
            get_all_tasks()
        elif choice == "0":
            break
        else:
            print("Некорректный выбор")


if __name__ == "__main__":
    main()
