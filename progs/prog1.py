def custom_sort_key(word):
    """
    Функція-ключ для сортування.
    Повертає кортеж: (пріоритет_мови, слово_в_нижньому_регістрі)
    """
 
    ukr_alphabet = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    

    first_char = word[0].lower()
    

    if first_char in ukr_alphabet:
        priority = 0
    else:
        priority = 1
        

    return (priority, word.lower())

def main():
    data_list = [
        'backend',          
        'Frontend',         
        'Database',         
        'алгоритм',         
        'Програміст',       
        'імплементація',    
        'Інтернет',         
        'єдність',          
        'Європа',           
        'їстоньки',         
        'Їхтіолог',         
        'скрипт',           
        'Відеокарта'        
    ]

    print("--- Заданий список ---")
    print(data_list)

    sorted_list = sorted(data_list, key=custom_sort_key)

    print("\n--- Відсортований список ---")
    print(sorted_list)

if __name__ == "__main__":
    main()