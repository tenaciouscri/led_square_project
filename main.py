import time
from api_client import APIClient
from cache_manager import CacheManager
from updater import Updater
from config import CONFIG

# Import the correct LED controller based on hardware
if CONFIG.get('use_real_hardware'):
    from led_controller import LEDController
else:
    from led_controller_test import LEDControllerTest as LEDController

def display_content(led_controller, content):
    """Helper function to display content"""
    print(f"📺 Content type: {content['type']}")
    print(f"   Frames: {len(content.get('frames', []))}")
    
    if content['type'] == 'static':
        frame = content['frames'][0]
        print(f"   Frame has {len(frame['pixels'])} pixels")
        led_controller.display_frame(frame['pixels'])
    elif content['type'] == 'animation':
        for i, frame in enumerate(content['frames']):
            print(f"   Displaying animation frame {i+1}/{len(content['frames'])}")
            led_controller.display_frame(frame['pixels'])
            time.sleep(frame['duration_ms'] / 1000)

def main():
    api_client = APIClient()
    led_controller = LEDController()
    cache_manager = CacheManager()
    updater = Updater()
    
    consecutive_errors = 0
    max_errors = 3
    
    # Update checking
    last_update_check = time.time()
    update_check_interval = CONFIG.get('update_check_interval', 3600)
    
    print("LED Square starting...")
    print(f"Device ID: {CONFIG['device_id']}")
    print(f"Client Version: {CONFIG.get('client_version', '1.0.0')}")
    print(f"Using real hardware: {CONFIG.get('use_real_hardware')}")
    
    while True:
        try:
            # Check for updates periodically
            if time.time() - last_update_check > update_check_interval:
                print("Checking for updates...")
                update_info = updater.check_for_updates()
                
                if update_info:
                    print(f"Update available: {update_info.get('changelog', 'New version')}")
                    updater.update_via_git()
                    print("Update failed, continuing with current version")
                else:
                    print("No updates available")
                
                last_update_check = time.time()
            
            # Fetch new display data
            display_data = api_client.get_display_data()
            
            if display_data and 'content' in display_data:
                consecutive_errors = 0
                cache_manager.save(display_data)
                display_content(led_controller, display_data['content'])
                poll_interval = display_data.get('poll_interval', CONFIG['poll_interval'])
                api_client.send_heartbeat(status="online")
                
            else:
                consecutive_errors += 1
                
                if consecutive_errors >= max_errors:
                    print(f"API unavailable (errors: {consecutive_errors}), using cached content...")
                    cached_data = cache_manager.load()
                    
                    if cached_data and 'content' in cached_data:
                        display_content(led_controller, cached_data['content'])
                    else:
                        print("No cached data available")
                        led_controller.clear()
                    
                    api_client.send_heartbeat(
                        status="error",
                        error_message="API unavailable, using cache"
                    )
                poll_interval = CONFIG['poll_interval']
            
            time.sleep(poll_interval)
            
        except KeyboardInterrupt:
            print("\nShutting down gracefully...")
            led_controller.clear()
            api_client.send_heartbeat(status="offline", error_message="Manual shutdown")
            break
            
        except Exception as e:
            consecutive_errors += 1
            print(f"Unexpected error: {e}")
            
            try:
                api_client.send_heartbeat(status="error", error_message=str(e))
            except:
                print("Failed to send error heartbeat")
            
            time.sleep(CONFIG['poll_interval'])

if __name__ == "__main__":
    main()