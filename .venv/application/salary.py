import datetime
from colorama import Fore, Style

def calculate_salary():
    current_time = datetime.datetime.now()
    print(Fore.BLUE + f"[{current_time}] " + Fore.GREEN + "Функция calculate_salary: " + Fore.WHITE + "выполняется расчёт заработной платы")