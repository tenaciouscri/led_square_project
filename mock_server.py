from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/v1/devices/<device_id>/display', methods=['GET'])
def get_display(device_id):
    """Return a simple test pattern"""
    print(f"📱 Device {device_id} requested display data")
    
    # Create a simple gradient pattern
    pixels = []
    for y in range(64):
        for x in range(64):
            # Create a gradient from left (red) to right (blue)
            r = int((x / 64) * 255)
            g = 100
            b = int(((64 - x) / 64) * 255)
            pixels.append([r, g, b])
    
    print(f"   Generated {len(pixels)} pixels")
    print(f"   First pixel: {pixels[0]}")
    print(f"   Last pixel: {pixels[-1]}")
    
    return jsonify({
        "device_id": device_id,
        "timestamp": "2024-01-15T10:30:00Z",
        "content": {
            "type": "static",
            "width": 64,
            "height": 64,
            "frames": [
                {
                    "duration_ms": 1000,
                    "pixels": pixels
                }
            ]
        },
        "poll_interval": 5
    })

@app.route('/v1/devices/<device_id>/heartbeat', methods=['POST'])
def heartbeat(device_id):
    data = request.json
    print(f"💓 Heartbeat from {device_id}: {data['status']} (uptime: {data['uptime_seconds']}s)")
    return jsonify({"status": "ok", "message": "heartbeat received"})

@app.route('/v1/updates/check', methods=['GET'])
def check_updates():
    print("🔍 Checking for updates...")
    return jsonify({
        "current_version": "1.0.0",
        "update_available": False
    })

if __name__ == '__main__':
    print("🚀 Mock API Server starting on http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000, use_reloader=False)