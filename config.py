import os
import time

CONFIG = {
    "device_id": os.getenv("DEVICE_ID", "panel_001"),
    "api_base_url": os.getenv("API_BASE_URL", "https://api.yourserver.com/v1"),
    "poll_interval": int(os.getenv("POLL_INTERVAL", "5")),
    "client_version": "1.0.0",
    "start_time": time.time(),  # Track when the app started
    "update_check_interval": int(os.getenv("UPDATE_CHECK_INTERVAL", "3600")),  # Default 1 hour
    "use_real_hardware": os.getenv("USE_REAL_HARDWARE", "false").lower() == "true",
}