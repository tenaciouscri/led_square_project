import requests
import subprocess
import sys
from config import CONFIG

class Updater:
    def __init__(self):
        self.base_url = CONFIG['api_base_url']
        self.current_version = CONFIG.get('client_version', '1.0.0')
    
    def check_for_updates(self):
        """Check if an update is available"""
        try:
            url = f"{self.base_url}/updates/check"
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()
            
            if data.get('update_available'):
                return data
            return None
        except Exception as e:
            print(f"Error checking for updates: {e}")
            return None
    
    def update_via_git(self):
        """Pull latest code from git repository"""
        try:
            print("Updating code via git pull...")
            result = subprocess.run(
                ['git', 'pull'],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.returncode == 0:
                print("Update successful! Restarting...")
                # Use os.execv to replace the current process
                import os
                os.execv(sys.executable, [sys.executable] + sys.argv)
            else:
                print(f"Git pull failed: {result.stderr}")
                return False
        except Exception as e:
            print(f"Error during update: {e}")
            return False