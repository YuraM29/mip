from application.salary import calculate_salary
from application.db.people import get_employees
import datetime
from colorama import init, Fore, Back, Style

# Инициализация colorama (для Windows, чтобы работали ANSI-коды)
init(autoreset=True)

if __name__ == '__main__':
    # Красивый заголовок
    print(Fore.CYAN + "=" * 50)
    print(Fore.GREEN + Style.BRIGHT + "Запуск программы «Бухгалтерия»")

    # Текущая дата и время с цветом
    current_datetime = datetime.datetime.now()
    current_date = datetime.date.today()

    print(Fore.YELLOW + f"Текущая дата и время: {current_datetime}")
    print(Fore.YELLOW + f"Текущая дата: {current_date}")
    print(Fore.MAGENTA + f"День недели: {current_date.strftime('%A')}")
    print(Fore.CYAN + "=" * 50)

    # Вызов функций
    calculate_salary()
    get_employees()

    print(Fore.CYAN + "=" * 50)
    print(Fore.GREEN + Style.BRIGHT + "Программа завершена")
    print(Fore.CYAN + "=" * 50)