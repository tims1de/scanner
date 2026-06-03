import sys
from scapy.all import sniff
from analyzer import WirelessAnalyzer
import alerts

INTERFACE = "wlan0mon"

def main():
    print(f"[*] Запуск мобильного сканера на интерфейсе {INTERFACE}...")
    print("[*] Ожидание 802.11 Beacon кадров. Нажмите Ctrl+C для остановки.\n")
    
    analyzer = WirelessAnalyzer()
    
    try:
        sniff(iface=INTERFACE, prn=analyzer.process_frame, store=0)
    except PermissionError:
        alerts.print_error("Скрипт необходимо запускать с правами суперпользователя (sudo)!")
    except Exception as e:
        alerts.print_error(f"Проверьте, переведен ли интерфейс в режим монитора. Подробности: {e}")

if __name__ == "__main__":
    main()