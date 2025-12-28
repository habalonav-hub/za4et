def calculate_salary():
    
    print("=" * 50)
    print("КАЛЬКУЛЯТОР ЗАРПЛАТЫ")
    print("=" * 50)
    
    try:
        hours = float(input("Введите количество отработанных часов: "))
        rate = float(input("Введите ставку оплаты за час (в рублях): "))
        
        if hours < 0:
            print("Ошибка: количество часов не может быть отрицательным!")
            return
        
        if rate < 0:
            print("Ошибка: ставка оплаты не может быть отрицательной!")
            return
        
        salary = hours * rate
        
        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТ РАСЧЕТА")
        print("=" * 50)
        print(f"Отработано часов: {hours:.2f}")
        print(f"Ставка за час: {rate:.2f} руб.")
        print(f"Итоговая зарплата: {salary:.2f} руб.")
        print("=" * 50)
        
    except ValueError:
        print("Ошибка: пожалуйста, вводите только числовые значения!")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

def calculate_multiple_salaries():
    
    print("=" * 50)
    print("КАЛЬКУЛЯТОР ЗАРПЛАТЫ (РЕЖИМ НЕСКОЛЬКИХ СОТРУДНИКОВ)")
    print("=" * 50)
    
    employees = []
    
    while True:
        print(f"\nСотрудник #{len(employees) + 1}")
        try:
            name = input("Введите ФИО сотрудника (или 'стоп' для завершения): ")
            
            if name.lower() == 'стоп':
                break
            
            hours = float(input("Введите количество отработанных часов: "))
            rate = float(input("Введите ставку оплаты за час (в рублях): "))
            
            if hours < 0 or rate < 0:
                print("Ошибка: значения не могут быть отрицательными!")
                continue
            
            salary = hours * rate
            employees.append({
                'name': name,
                'hours': hours,
                'rate': rate,
                'salary': salary
            })
            
            print(f"Зарплата для {name}: {salary:.2f} руб.")
            
        except ValueError:
            print("Ошибка: пожалуйста, вводите корректные числовые значения!")
    
    if employees:
        print("\n" + "=" * 50)
        print("ИТОГОВЫЙ ОТЧЕТ")
        print("=" * 50)
        
        total_salary = 0
        for i, emp in enumerate(employees, 1):
            print(f"{i}. {emp['name']}:")
            print(f"   Часы: {emp['hours']:.2f}, Ставка: {emp['rate']:.2f} руб.")
            print(f"   Зарплата: {emp['salary']:.2f} руб.")
            total_salary += emp['salary']
            print()
        
        print(f"Общая сумма выплат: {total_salary:.2f} руб.")
        print(f"Количество сотрудников: {len(employees)}")
    else:
        print("\nНет данных для отчета.")

def main():
    while True:
        print("\n" + "=" * 50)
        print("ГЛАВНОЕ МЕНЮ")
        print("=" * 50)
        print("1. Расчет зарплаты для одного сотрудника")
        print("2. Расчет зарплаты для нескольких сотрудников")
        print("3. Выход")
        print("=" * 50)
        
        choice = input("Выберите действие (1-3): ")
        
        if choice == '1':
            calculate_salary()
        elif choice == '2':
            calculate_multiple_salaries()
        elif choice == '3':
            print("Спасибо за использование программы! До свидания!")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите 1, 2 или 3.")
        
        input("\nНажмите Enter для продолжения...")

if __name__ == "__main__":
    main()