import json
import os

def main():
    filename = "students.json"

    if not os.path.exists(filename):
        print(f"Помилка: Файл '{filename}' не знайдено.")
        print("Будь ласка, спочатку запустіть prog2.py, щоб створити цей файл.")
        return

    print(f"--- Читання даних з файлу {filename} ---\n")

    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)

        for surname, info in data.items():
            name = info[0]
            patronymic = info[1]
            year = info[2]
            
            print(f"Прізвище: {surname}")
            print(f"Ім'я та по батькові: {name} {patronymic}")
            print(f"Рік народження: {year}")
            print("-" * 20) # Розділювач

    except Exception as e:
        print(f"Виникла помилка при читанні файлу: {e}")

if __name__ == "__main__":
    main()