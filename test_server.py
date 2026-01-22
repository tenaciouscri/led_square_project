import requests
import json

API_BASE_URL = "http://localhost:5000/v1"
DEVICE_ID = "panel_test_001"

print("Testing mock server...")
print("=" * 50)

# Test 1: Get display data
print("\n1️⃣ Testing GET /devices/{id}/display")
try:
    response = requests.get(f"{API_BASE_URL}/devices/{DEVICE_ID}/display")
    print(f"   Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Device ID: {data['device_id']}")
        print(f"   ✅ Content type: {data['content']['type']}")
        print(f"   ✅ Dimensions: {data['content']['width']}x{data['content']['height']}")
        print(f"   ✅ Frames: {len(data['content']['frames'])}")
        print(f"   ✅ Pixels in first frame: {len(data['content']['frames'][0]['pixels'])}")
        print(f"   ✅ First pixel: {data['content']['frames'][0]['pixels'][0]}")
        print(f"   ✅ Poll interval: {data['poll_interval']}")
    else:
        print(f"   ❌ Error: {response.text}")
except Exception as e:
    print(f"   ❌ Exception: {e}")

# Test 2: Send heartbeat
print("\n2️⃣ Testing POST /devices/{id}/heartbeat")
try:
    heartbeat_data = {
        "status": "online",
        "client_version": "1.0.0",
        "uptime_seconds": 123,
        "error_message": None
    }
    response = requests.post(f"{API_BASE_URL}/devices/{DEVICE_ID}/heartbeat", json=heartbeat_data)
    print(f"   Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Response: {data}")
    else:
        print(f"   ❌ Error: {response.text}")
except Exception as e:
    print(f"   ❌ Exception: {e}")

# Test 3: Check updates
print("\n3️⃣ Testing GET /updates/check")
try:
    response = requests.get(f"{API_BASE_URL}/updates/check")
    print(f"   Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"   ✅ Update available: {data['update_available']}")
    else:
        print(f"   ❌ Error: {response.text}")
except Exception as e:
    print(f"   ❌ Exception: {e}")

print("\n" + "=" * 50)
print("Testing complete!")