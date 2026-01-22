import requests
import time
from config import CONFIG

class APIClient():
    def __init__(self):
        self.base_url = CONFIG['api_base_url']
        self.device_id = CONFIG['device_id']

    def get_display_data(self):
        url = f"{self.base_url}/devices/{self.device_id}/display"
        
        try:
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error fetching display data: {e}")
            return None
        
    def send_heartbeat(self, status="online", error_message=None):
        uptime = int(time.time() - CONFIG['start_time'])
        data = {
            "status": status,
            "client_version": CONFIG.get('client_version', '1.0.0'),
            "uptime_seconds": uptime,
            "error_message": error_message
        }

        url = f"{self.base_url}/devices/{self.device_id}/heartbeat"
        
        try:
            response = requests.post(url, json=data)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error sending heartbeat: {e}")
            return None
        