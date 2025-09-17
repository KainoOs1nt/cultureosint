import requests
import os
import csv
from time import sleep
from bs4 import BeautifulSoup
from colorama import Fore, init

init(autoreset=True)

class PhoneChecker:
    def __init__(self):
        self.__check_number_link = 'https://htmlweb.ru/geo/api.php?json&telcod='
        self.__not_found_text = 'Информация отсутствует'

    def check_phone(self):
        try:
            os.system('cls' if os.name == 'nt' else 'clear')
            self.print_phone_art()
            user_number = input('\nВведите номер телефона\n └ [Пример: +79999993993]: ').strip()
            
            if not user_number:
                print('\nОшибка\n └ Введите номер телефона!\n')
                sleep(2)
                return

            print('\nПоиск данных...\n')
            number_data = self.__get_number_data(user_number)

            if number_data.get('limit', 1) <= 0:
                print('\nЛимиты исчерпаны\n └ Обратитесь к администратору')
                sleep(2)
                return

            self.__print_results(number_data, user_number)
            
        except KeyboardInterrupt:
            print('\nОтмена операции\n')
            sleep(1)

    def __get_number_data(self, number):
        try:
            response = requests.get(
                self.__check_number_link + number,
                headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            )
            return response.json() if response.ok else {'status_error': True}
        except requests.exceptions.ConnectionError:
            return {'status_error': True}

    def __print_results(self, data, number):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_phone_art()
        
        if data.get('status_error'):
            print('\nДанные не найдены\n')
            sleep(2)
            return

        country = data.get('country', {})
        region = data.get('region', {})
        other = data.get('0', {})
        
        max_length = max(
            len(str(country.get('name', self.__not_found_text))),
            len(str(region.get('name', self.__not_found_text))),
            len(str(other.get('name', self.__not_found_text))),
            len(str(other.get('oper', self.__not_found_text))) + 10,
            30
        )
        box_width = max_length + 16
        
        print('\n╔' + '═' * (box_width - 2) + '╗')
        print('║' + 'РЕЗУЛЬТАТЫ ПОИСКА'.center(box_width - 2) + '║')
        print('╠' + '═' * (box_width - 2) + '╣')
        
        def format_line(label, value):
            value_str = str(value) if value not in [None, ''] else self.__not_found_text
            return f'║ {label:<10}: {value_str:<{max_length}} ║'
        
        print(format_line('Страна', country.get('name')))
        print(format_line('Регион', region.get('name')))
        print(format_line('Город', other.get('name')))
        print(format_line('Оператор', other.get('oper')))
        
        coords = f"{other.get('latitude', '')}, {other.get('longitude', '')}" 
        print(format_line('Координаты', coords if coords != ', ' else self.__not_found_text))
        
        print('╚' + '═' * (box_width - 2) + '╝')
        
        print('\nПолезные ссылки:')
        print(f'├ WhatsApp: https://api.whatsapp.com/send?phone={number}')
        print(f'├ Telegram: https://t.me/{number}')
        print(f'└ Позвонить: tel:{number}')

        input('\nНажмите Enter чтобы вернуться в меню...')

    def print_phone_art(self):
        print(r"""
  _   _                 _               
 | \ | |_   _ _ __ ___ | |__   ___ _ __ 
 |  \| | | | | '_ ` _ \| '_ \ / _ \ '__|
 | |\  | |_| | | | | | | |_) |  __/ |   
 |_| \_|\__,_|_| |_| |_|_.__/ \___|_|   """)


class IPChecker:
    def __init__(self):
        self.api_url = "http://ip-api.com/json/"

    def get_ip_info(self, ip_address):
        try:
            response = requests.get(f"{self.api_url}{ip_address}")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Ошибка подключения: {e}")
            return None

    def check_ip(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_ip_art()
        ip = input("\nВведите IP-адрес: ")
        
        if not ip:
            print("Ошибка: IP-адрес не может быть пустым")
            sleep(2)
            return

        print("\nИщем информацию...")
        data = self.get_ip_info(ip)
        
        if data and data.get('status') == 'success':
            self.__print_results(data)
        else:
            print("\nНе удалось получить информацию об IP")
        
        input("\nНажмите Enter чтобы продолжить...")

    def __print_results(self, data):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_ip_art()
        
        print("\n╔══════════════════════════════════════╗")
        print("║          ИНФОРМАЦИЯ ОБ IP           ║")
        print("╠══════════════════════════════════════╣")
        
        info_items = [
            ("IP-адрес", data.get('query', 'N/A')),
            ("Страна", f"{data.get('country', 'N/A')} ({data.get('countryCode', 'N/A')})"),
            ("Регион", f"{data.get('regionName', 'N/A')} ({data.get('region', 'N/A')})"),
            ("Город", data.get('city', 'N/A')),
            ("Индекс", data.get('zip', 'N/A')),
            ("Координаты", f"{data.get('lat', 'N/A')}, {data.get('lon', 'N/A')}"),
            ("Часовой пояс", data.get('timezone', 'N/A')),
            ("Провайдер", data.get('isp', 'N/A')),
            ("Организация", data.get('org', 'N/A')),
            ("AS", data.get('as', 'N/A'))
        ]
        
        for name, value in info_items:
            print(f"║ {name:<15}: {value:<20} ║")
        
        print("╚══════════════════════════════════════╝")

    def print_ip_art(self):
        print(r"""
  ___         _        __       
 |_ _|_ __   (_)_ __  / _| ___  
  | || '_ \  | | '_ \| |_ / _ \ 
  | || |_) | | | | | |  _| (_) |
 |___| .__/  |_|_| |_|_|  \___/ 
     |_|                        """)


class CarNumberChecker:
    def search_car_number(self, number):
        url = "https://www.nomerogram.ru/search"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        params = {"number": number}
        
        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.text, 'html.parser')
            result = soup.find('div', class_='search-result')
            
            os.system('cls' if os.name == 'nt' else 'clear')
            self.print_car_art()
            
            if result:
                print("\n╔══════════════════════════════════════╗")
                print("║        РЕЗУЛЬТАТЫ ПОИСКА АВТО        ║")
                print("╠══════════════════════════════════════╣")
                print(f"║ Номер: {number:<26} ║")
                print("╠══════════════════════════════════════╣")
                print(f"║ {result.text.strip():<34} ║")
                print("╚══════════════════════════════════════╝")
            else:
                print("\nДанные по номеру не найдены")
                
        except Exception as e:
            print("\nОшибка при поиске:", e)
        
        input("\nНажмите Enter чтобы продолжить...")

    def print_car_art(self):
        print(r"""
   ____           _   _                 
  / ___|__ _ _ __| \ | |_   _ _ __ ___  
 | |   / _` | '__|  \| | | | | '_ ` _ \ 
 | |__| (_| | |  | |\  | |_| | | | | | |
  \____\__,_|_|  |_| \_|\__,_|_| |_| |_|                   """)


class SocialMediaChecker:
    def check_social_media(self, nickname):
        sites = {
            "ВКонтакте": f"https://vk.com/{nickname}",
            "YouTube": f"https://youtube.com/@{nickname}",
            "Telegram": f"https://t.me/{nickname}",
            "GitHub": f"https://github.com/{nickname}",
            "Twitter": f"https://twitter.com/{nickname}"
        }
        
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_social_art()
        
        print(f"\n🔍 Проверяем ник '{nickname}' в соцсетях...\n")
        
        results = []
        for name, url in sites.items():
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    results.append(f"║ {name:<12} │ {url:<35} │ ✅ Найдено ║")
                else:
                    results.append(f"║ {name:<12} │ {url:<35} │ ❌ Нет     ║")
            except:
                results.append(f"║ {name:<12} │ {url:<35} │ ⚠️ Ошибка  ║")
        
        print("╔══════════════╤═══════════════════════════════╤═══════════╗")
        print("║ Соцсеть      │ Ссылка                        │ Статус    ║")
        print("╠══════════════╪═══════════════════════════════╪═══════════╣")
        print("\n".join(results))
        print("╚══════════════╧═══════════════════════════════╧═══════════╝")
        
        input("\nНажмите Enter чтобы продолжить...")

    def print_social_art(self):
        print(r"""
  _   _ _      _    ___        __       
 | \ | (_) ___| | _|_ _|_ __  / _| ___  
 |  \| | |/ __| |/ /| || '_ \| |_ / _ \ 
 | |\  | | (__|   < | || | | |  _| (_) |
 |_| \_|_|\___|_|\_\___|_| |_|_|  \___/  """)


class CardChecker:
    def check_card(self, card_number):
        card_number = ''.join(c for c in card_number if c.isdigit())
        
        if len(card_number) < 13 or len(card_number) > 19:
            return {"error": "Неверная длина номера карты"}
        
        def luhn_check(num):
            total = 0
            for i, digit in enumerate(reversed(num)):
                n = int(digit)
                if i % 2 == 1:
                    n *= 2
                    if n > 9:
                        n = (n // 10) + (n % 10)
                total += n
            return total % 10 == 0
        
        is_valid = luhn_check(card_number)
        
        try:
            response = requests.get(
                f"https://lookup.binlist.net/{card_number[:8]}",
                headers={
                    "Accept-Version": "3",
                    "User-Agent": "Mozilla/5.0"
                }
            )
            
            if response.status_code == 200:
                data = response.json()
                return {
                    "bank": data.get("bank", {}).get("name", "Неизвестно"),
                    "brand": data.get("brand", "Неизвестно"),
                    "type": data.get("type", "Неизвестно"),
                    "country": data.get("country", {}).get("name", "Неизвестно"),
                    "valid": is_valid
                }
            return {"error": "Сервис недоступен"}
        except Exception as e:
            return {"error": f"Ошибка: {str(e)}"}

    def print_card_art(self):
        print(r"""
   ____              _ _        __       
  / ___|__ _ _ __ __| (_)_ __  / _| ___  
 | |   / _` | '__/ _` | | '_ \| |_ / _ \ 
 | |__| (_| | | | (_| | | | | |  _| (_) |
  \____\__,_|_|  \__,_|_|_| |_|_|  \___/ 
                                         """)
        print("="*50)
        print("ПРОВЕРКА БАНКОВСКОЙ КАРТЫ".center(50))
        print("="*50)

    def run_check(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_card_art()
        
        card_num = input("\nВведите номер карты: ").strip()
        if not card_num:
            print("\nОшибка: номер карты не может быть пустым")
            sleep(2)
            return
        
        result = self.check_card(card_num)
        
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_card_art()
        
        if "error" in result:
            print(f"\nОшибка: {result['error']}")
        else:
            print("\n╔══════════════════════════════════════╗")
            print("║        ИНФОРМАЦИЯ О КАРТЕ          ║")
            print("╠══════════════════════════════════════╣")
            print(f"║ Банк:        {result['bank']:<25} ║")
            print(f"║ Бренд:       {result['brand']:<25} ║")
            print(f"║ Тип:         {result['type']:<25} ║")
            print(f"║ Страна:      {result['country']:<25} ║")
            print(f"║ Валидность:  {'Да' if result['valid'] else 'Нет':<25} ║")
            print("╚══════════════════════════════════════╝")
        
        input("\nНажмите Enter чтобы продолжить...")


class EmailChecker:
    def check_email(self, email):
        sites = {
            'Google': 'https://accounts.google.com/signup',
            'Яндекс': 'https://passport.yandex.ru/registration',
            'Mail.ru': 'https://account.mail.ru/signup',
            'ВКонтакте': 'https://vk.com/join',
            'Одноклассники': 'https://ok.ru/',
            'Telegram': 'https://telegram.org/',
            'Avito': 'https://www.avito.ru/#login?authsrc=h',
            'Wildberries': 'https://www.wildberries.ru/security/login',
            'Steam': 'https://store.steampowered.com/join/',
            'Epic Games': 'https://www.epicgames.com/account/register'
        }
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        found_registrations = []
        
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_email_art()
        print(f"\n🔍 Проверяем email: {email}\n")
        
        for site, url in sites.items():
            try:
                print(f"Проверяем {site}...", end=' ', flush=True)
                session = requests.Session()
                response = session.get(url, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    found_registrations.append(site)
                    print("✅")
                else:
                    print("❌")
                
                sleep(2)
                
            except Exception as e:
                print(f"⚠️ Ошибка: {str(e)}")
        
        return found_registrations

    def print_email_art(self):
        print(r"""
   _____                 _ _ 
 | ____|_ __ ___   __ _(_) |
 |  _| | '_ ` _ \ / _` | | |
 | |___| | | | | | (_| | | |
 |_____|_| |_| |_|\__,_|_|_|
                            """)
        print("="*50)
        print("ПРОВЕРКА EMAIL НА РЕГИСТРАЦИИ".center(50))
        print("="*50)

    def run_check(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_email_art()
        
        email = input("\nВведите email для проверки: ").strip()
        if not email or '@' not in email:
            print("\n❌ Ошибка: введите корректный email")
            sleep(2)
            return
        
        results = self.check_email(email)
        
        os.system('cls' if os.name == 'nt' else 'clear')
        self.print_email_art()
        
        print("\n╔══════════════════════════════════════╗")
        print("║         РЕЗУЛЬТАТЫ ПРОВЕРКИ        ║")
        print("╠══════════════════════════════════════╣")
        
        if results:
            for i, site in enumerate(results, 1):
                print(f"║ {i}. {site:<32} ║")
        else:
            print("║      Регистрации не обнаружены      ║")
        
        print("╚══════════════════════════════════════╝")
        input("\nНажмите Enter чтобы продолжить...")


class DatabaseSearcher:
    @staticmethod
    def search_in_files(folder_path, keyword):
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)

            if filename.endswith('.txt'):
                with open(file_path, 'r', encoding='utf-8') as file:
                    for line in file:
                        if keyword in line:
                            yield line.strip()

            elif filename.endswith('.csv'):
                with open(file_path, 'r', encoding='utf-8') as file:
                    reader = csv.reader(file)
                    for row in reader:
                        for item in row:
                            if keyword in item:
                                yield ', '.join(row).strip()

    @staticmethod
    def get_folder_size(folder_path):
        total_size = 0
        for dirpath, dirnames, filenames in os.walk(folder_path):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                total_size += os.path.getsize(fp)
        return total_size / (1024 * 1024)  # Размер в мегабайтах

    def print_db_art(self):
        print(Fore.WHITE + "-" * 50)
        print(Fore.WHITE + "ПОИСК ПО БАЗЕ ДАННЫХ".center(50))
        print(Fore.WHITE + "-" * 50)

    def run_search(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            self.print_db_art()
            
            folder_path = 'database'
            if not os.path.exists(folder_path):
                os.makedirs(folder_path)
                
            folder_size = self.get_folder_size(folder_path)
            print(Fore.WHITE + f"Размер папки 'database': {folder_size:.2f} MB")
            print(Fore.WHITE + "-" * 50)
            
            keyword = input(Fore.WHITE + "Введите запрос (или 0 для выхода): ").strip()
            
            if keyword == '0':
                print(Fore.WHITE + "Выход из программы...".center(50))
                break
                
            found_lines = self.search_in_files(folder_path, keyword)
            
            print("\n" + Fore.WHITE + "Найденные строки:")
            results_found = False
            for line in found_lines:
                print(Fore.WHITE + line.center(50))
                results_found = True
                
            if not results_found:
                print(Fore.BLUE + "Не найдено строк, содержащих ключевое слово.".center(50))

            print("\n" + Fore.WHITE + "=" * 50)
            print(Fore.GREEN + "Нажмите Enter, чтобы вернуться в меню".center(50))
            input()


def print_main_art():
    print(r"""
    ⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡠⠀
    ⠀⠀⠀⠀⠈⣦⡀⠀⠀⠀⠀⠙⢶⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⠖⢂⡞⠀⠀
    ⠀⠀⠀⠀⠀⣼⡇⠀⠀⠀⠀⠀⠈⣿⣆⠀⠀⢀⡴⠋⠀⠀⣰⣿⠁⠀⢸⣧⠀⠀
    ⠀⠀⠀⠀⢠⣿⡇⠀⠀⠀⠀⠀⠀⣿⠿⠀⢀⣿⠃⠀⠀⢰⣿⡏⠀⠀⢸⣿⣄⠀
    ⠀⠀⠀⠀⣪⣷⡆⠀⠀⠀⠀⢀⣜⡛⡟⠀⠸⣟⡆⠀⠀⠘⣛⡳⠀⠀⠈⣿⣿⡄
    ⠀⠀⠀⠀⢟⣭⣷⡀⠀⠀⢀⣯⣟⡟⠀⠀⠀⠟⣽⡧⠀⢸⣟⠻⡆⠀⠀⢰⣦⣝
    ⠀⠀⠀⠀⠸⡟⣿⡿⣦⠀⠟⠉⡉⣠⡦⣠⡷⠀⡵⠟⢃⣼⡿⣿⠀⠀⢀⣾⣛⠿
    ⠀⠀⠀⠀⠀⠀⠻⠇⢿⠀⡆⢾⠃⠛⠡⣉⣠⣤⣤⣶⣿⢹⣿⠈⠀⢀⣼⡿⣿⡆
    ⠀⠀⠀⠀⠀⠀⠀⠀⢀⣼⣿⣌⠀⢰⢤⣄⡉⠛⠉⣚⠋⢈⣁⣠⣴⡟⣿⣧⠸⠃
    ⠀⠀⠀⠀⠀⠀⠀⠀⢸⡿⠿⠻⠷⠄⢱⣄⠈⠻⠿⠿⠟⣻⣿⠏⣿⡇⢸⠏⠀⠀
    ⠀⠀⠀⠀⠀⠀⠀⠀⣸⡷⠀⠀⣠⣴⣧⠙⣷⣤⡀⠚⠿⠿⠋⠰⠛⠁⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⢀⣾⣿⣿⣿⣾⣿⣿⣿⡿⠀⠈⢿⣿⡆⠀⠱⣶⣾⣷⡀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⠈⢹⣿⣿⣿⣿⡿⠋⠁⠀⡀⠈⠻⣿⣦⠀⠈⠻⣿⣿⣦⡀⠀⠀⠀
    ⠀⠀⠀⠀⠀⠀⠠⣭⣿⣿⣿⣴⣶⣶⣿⠁⠀⠀⠘⢿⣧⠀⠀⠙⣿⣿⠻⣦⠀⠀
    ⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⣿⠿⠟⠛⠁⠀⠀⠀⠀⠘⣿⡄⠀⠀⠹⣿⣧⠈⢣⠀
    ⠀⠀⠀⠀⠀⠀⠀⠈⠉⠁⠀⢰⣄⠀⠀⠀⢢⠀⠀⠀⢸⡇⠈⡀⠀⢿⣿⡆⠀⠀
    ⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣿⣿⣷⡀⠀⠈⡇⠀⠀⢸⠇⢰⡇⠀⣼⣿⡇⠀⠀
    ⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⠟⡛⠛⠛⢇⠀⣸⡗⠀⠀⠘⢀⣾⠇⢀⣿⣿⠃⠀⠀
    ⠀⠀⠀⠀⠀⠀⠀⡿⠁⣼⡀⠀⠀⢀⣴⣿⠃⠀⠀⢁⣾⡿⢀⣾⣿⠏⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⠀⠀⠇⠀⠈⠻⢶⡾⠿⠛⠁⠀⣀⣴⣿⣿⣶⣿⣿⠋⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⣠⣶⡿⣿⣿⣶⣦⣴⣦⣶⣶⣿⣿⣿⣿⣿⠿⠋⠀⠀⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⣿⠀⠀⠀⠀⠈⠙⠛⠻⠟⠿⠻⠛⠛⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    ⠀⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
    ═══════════════════════════════════════
          ПОИСКОВАЯ СИСТЕМА OSINT     
    ═══════════════════════════════════════
    """)


def print_menu():
    print("""
    1. Поиск по IP             5. Поиск по нику
    2. Поиск по базе данных    6. Поиск по банковской карте
    3. Поиск по номеру машины  7. Поиск по номеру телефона
    4. Поиск по почте          0. Выход
    ═══════════════════════════════════════
    """)


def main():
    phone_checker = PhoneChecker()
    ip_checker = IPChecker()
    car_checker = CarNumberChecker()
    social_checker = SocialMediaChecker()
    card_checker = CardChecker()
    email_checker = EmailChecker()
    db_searcher = DatabaseSearcher()
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print_main_art()
        print_menu()
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            ip_checker.check_ip()
        elif choice == "2":
            db_searcher.run_search()
        elif choice == "3":
            os.system('cls' if os.name == 'nt' else 'clear')
            car_checker.print_car_art()
            car_number = input("\nВведите номер автомобиля (пример: А123БВ777): ").strip()
            if car_number:
                car_checker.search_car_number(car_number)
            else:
                print("\nОшибка: номер не может быть пустым")
                sleep(2)
        elif choice == "4":
            email_checker.run_check()
        elif choice == "5":
            os.system('cls' if os.name == 'nt' else 'clear')
            social_checker.print_social_art()
            nickname = input("\nВведите никнейм: ").strip()
            if nickname:
                social_checker.check_social_media(nickname)
            else:
                print("\nОшибка: никнейм не может быть пустым")
                sleep(2)
        elif choice == "6":
            card_checker.run_check()
        elif choice == "7":
            phone_checker.check_phone()
        elif choice == "0":
            print("\nВыход из системы...")
            break
        else:
            print("\nНеверный выбор!")
            sleep(1)


if __name__ == "__main__":
    if os.name == 'nt':
        os.system('chcp 65001 > nul')
        os.system('mode con: cols=120 lines=50')
    main()