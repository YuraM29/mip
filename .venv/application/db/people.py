import datetime
from colorama import Fore, Style

def get_employees():
    current_date = datetime.date.today()
    print(Fore.BLUE + f"[{current_date}] " + Fore.CYAN + "Функция get_employees: " + Fore.WHITE + "получение данных о сотрудниках")