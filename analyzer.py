from scapy.all import Dot11, Dot11Beacon, Dot11Elt
import alerts

WHITELIST = {
    "Test_Resto": "00:11:22:33:44:55"
}

class WirelessAnalyzer:
    def __init__(self):
        self.seen_networks = set()

    def process_frame(self, packet):
        """Разбор кадра и первичный фильтр"""
        if not packet.haslayer(Dot11Beacon):
            return

        bssid = packet[Dot11].addr2
        
        try:
            ssid = packet[Dot11Elt].info.decode('utf-8')
        except UnicodeDecodeError:
            ssid = "<Скрытая сеть или ошибка>"

        if not ssid:
            return

        unique_id = f"{ssid}_{bssid}"

        if unique_id not in self.seen_networks:
            self.seen_networks.add(unique_id)
            self._check_against_whitelist(ssid, bssid)

    def _check_against_whitelist(self, ssid, bssid):
        """Сверка параметров с эталонными значениями"""
        if ssid in WHITELIST:
            if bssid.lower() != WHITELIST[ssid].lower():
                alerts.print_alert(ssid, WHITELIST[ssid], bssid)
            else:
                alerts.print_legal_network(ssid, bssid)
        else:
            alerts.print_radar_info(ssid, bssid)