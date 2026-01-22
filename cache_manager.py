import json
import os

class CacheManager:
    def __init__(self, cache_dir="./cache"):
        self.cache_dir = cache_dir
        os.makedirs(cache_dir, exist_ok=True)
        self.cache_file = os.path.join(cache_dir, "last_display.json")
    
    def save(self, data):
        try:
            with open(self.cache_file, 'w') as f:
                json.dump(data, f)
            return True
        except Exception as e:
            print(f"Error saving cache: {e}")
            return False
    
    def load(self):
        try:
            if os.path.exists(self.cache_file):
                with open(self.cache_file, 'r') as f:
                    return json.load(f)
        except Exception as e:
            print(f"Error loading cache: {e}")
        return None