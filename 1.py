def clear_screen():
    print("\n" * 50)  

def calculate_average():
    while True:
        clear_screen()
        print("=== Обчислити середнє арифметичне ===")
        print("Введіть числа через пробіл (або 'q' для повернення до головного меню):")
        
        user_input = input("> ")
        if user_input.lower() == 'q':
            break
        
        try:
            numbers = [float(num) for num in user_input.split()]
            if len(numbers) == 0:
                print("Помилка: Ви не ввели жодного числа.")
            else:
                average = sum(numbers) / len(numbers)
                print(f"\nВи ввели {len(numbers)} чисел.")
                print(f"Середнє арифметичне: {average:.2f}")
        except ValueError:
            print("Помилка: Введіть лише числа, розділені пробілами.")
        
        print("\nБажаєте повторити обчислення? (1 - Так, 2 - Повернутися до головного меню)")
        choice = input("> ")
        if choice != '1':
            break

def theory_menu():
    while True:
        clear_screen()
        print("=== Теоретичний матеріал ===")
        print("1. Що таке середнє арифметичне?")
        print("2. Формула")
        print("3. Приклади")
        print("4. Повернутися до головного меню")
        print("Виберіть пункт (1-4 або 'q' для виходу):")
        
        choice = input("> ")
        clear_screen()
        
        if choice == '1':
            print("=== Що таке середнє арифметичне ===")
            print("Середнє арифметичне — це сума всіх чисел набору, поділена на їх кількість.")
            print("Використовується для знаходження 'типового' значення в наборі даних.")
        elif choice == '2':
            print("=== Формула ===")
            print("Середнє арифметичне: A = (x₁ + x₂ + ... + xₙ) / n")
            print("Де x₁, x₂, ..., xₙ — числа, n — кількість чисел.")
        elif choice == '3':
            print("=== Приклади ===")
            print("Приклад 1: Для чисел 2, 4, 6")
            print("Середнє = (2 + 4 + 6) / 3 = 12 / 3 = 4")
            print("Приклад 2: Для чисел 1.5, 2.5, 3.5")
            print("Середнє = (1.5 + 2.5 + 3.5) / 3 = 7.5 / 3 = 2.5")
        elif choice == '4' or choice.lower() == 'q':
            break
        else:
            print("Помилка: Виберіть пункт від 1 до 4 або 'q'.")
        
        input("\nНатисніть Enter, щоб продовжити...")

def about_author():
    clear_screen()
    print("=== Інформація про автора ===")
    print("Автор: Сондак Ярослав Романович")
    print("Група: ПД-25")
    print("Університет:  Державний університет інформаційно-комунікаційних технологій")
    print("Рік: 2025")
    input("\nНатисніть Enter, щоб повернутися до головного меню...")

def main_menu():
    while True:
        clear_screen()
        print("=== Калькулятор середнього арифметичного ===")
        print("1. Обчислити середнє арифметичне")
        print("2. Теоретичний матеріал")
        print("3. Інформація про автора")
        print("4. Вихід")
        print("Виберіть пункт (1-4 або 'q' для виходу):")
        
        choice = input("> ")
        
        if choice == '1':
            calculate_average()
        elif choice == '2':
            theory_menu()
        elif choice == '3':
            about_author()
        elif choice == '4' or choice.lower() == 'q':
            print("Програма завершена.")
            break
        else:
            print("Помилка: Виберіть пункт від 1 до 4 або 'q'.")
            input("\nНатисніть Enter, щоб продовжити...")

if __name__ == "__main__":
    main_menu()