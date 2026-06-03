RED = '\033[91m'
GREEN = '\033[92m'
RESET = '\033[0m'

def print_alert(ssid, expected_mac, actual_mac):
    """Вывод критического предупреждения при обнаружении Evil Twin"""
    print(f"\n{RED}[!!!] ВНИМАНИЕ! КРИТИЧЕСКАЯ УГРОЗА! {RESET}")
    print(f"{RED}[!!!] Обнаружен 'Злой двойник' (Evil Twin) сети: {ssid}{RESET}")
    print(f"      Ожидаемый (легальный) MAC : {expected_mac}")
    print(f"      Фактический (фейковый) MAC: {actual_mac}\n")

def print_legal_network(ssid, bssid):
    """Вывод информации о подтвержденной безопасной сети"""
    print(f"{GREEN}[+] Найдена легальная сеть: {ssid} ({bssid}){RESET}")

def print_radar_info(ssid, bssid):
    """Вывод информации о прочих сторонних сетях в эфире"""
    print(f"[*] В эфире: {ssid} (MAC: {bssid})")

def print_error(message):
    """Вывод системных ошибок"""
    print(f"{RED}[ОШИБКА] {message}{RESET}")