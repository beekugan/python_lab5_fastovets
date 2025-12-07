import sys
import time

from progs import prog1, prog2, prog3

def print_separator(title):
    """Допоміжна функція для гарного виводу розділювачів"""
    print("\n" + "=" * 50)
    print(f" >>> ЗАПУСК: {title}")
    print("=" * 50 + "\n")

def main():
    print("Лабораторна робота. Тема: Робота з файлами.")
    print("Студент: Фастовець (приклад)")
    

    print_separator("Програма 1 (Сортування слів)")
    prog1.main()
    time.sleep(1) #

    print_separator("Програма 2 (Створення JSON файлу)")
    prog2.main()
    time.sleep(1)


    print_separator("Програма 3 (Читання JSON файлу)")
    prog3.main()
    
    print("\n" + "=" * 50)
    print(" Всі завдання виконано успішно!")
    print("=" * 50)

if __name__ == "__main__":
    main()