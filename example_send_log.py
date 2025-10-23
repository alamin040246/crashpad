"""
Example script to send logs to the API

Only timestamp and project are required.
All other fields are optional.
"""
import requests
from datetime import datetime

# Your API endpoint
API_URL = "http://127.0.0.1:8000/api/logs"

# Minimal log (only required fields)
minimal_log = {
    "timestamp": datetime.now().isoformat(),
    "project": "XYZ"
}

try:
    response = requests.post(API_URL, json=minimal_log, timeout=5)
    if response.status_code == 200:
        print("✅ Minimal log sent successfully!")
except Exception as e:
    print(f"❌ Failed: {e}")

# Full log with all fields
log_data = {
    "timestamp": datetime.now().isoformat(),
    "level": "INFO",
    "logger": "django.utils.autoreload",
    "message": "Watching for file changes with StatReloader",
    "pathname": "D:\\rnd\\_\\kazi\\kazi-rich-account-be\\venv\\Lib\\site-packages\\django\\utils\\autoreload.py",
    "lineno": 668,
    "exc_info": None,
    "request_method": None,
    "request_url": None,
    "user": None,
    "GET": None,
    "POST": None,
    "headers": None,
    "project": "XYZ"
}

# Send the log
try:
    response = requests.post(API_URL, json=log_data, timeout=5)
    
    if response.status_code == 200:
        result = response.json()
        print(f"✅ Success: {result['message']}")
        print(f"   Filename: {result['filename']}")
        print(f"   Project: {result['project']}")
    else:
        print(f"❌ Error: {response.status_code}")
        print(f"   Detail: {response.json()}")
        
except Exception as e:
    print(f"❌ Failed to send log: {e}")


# Example with more details (request info)
log_with_request = {
    "timestamp": datetime.now().isoformat(),
    "level": "ERROR",
    "logger": "django.request",
    "message": "Internal Server Error: /api/users/",
    "pathname": "D:\\myproject\\views.py",
    "lineno": 45,
    "exc_info": {
        "type": "ValueError",
        "value": "Invalid user ID",
        "traceback": ["line 1", "line 2", "line 3"]
    },
    "request_method": "POST",
    "request_url": "/api/users/",
    "user": "john@example.com",
    "GET": {},
    "POST": {"username": "john", "email": "john@example.com"},
    "headers": {
        "Content-Type": "application/json",
        "User-Agent": "Mozilla/5.0"
    },
    "project": "XYZ"
}

try:
    response = requests.post(API_URL, json=log_with_request, timeout=5)
    
    if response.status_code == 200:
        result = response.json()
        print(f"\n✅ Success (with request info): {result['message']}")
        print(f"   Filename: {result['filename']}")
    else:
        print(f"\n❌ Error: {response.status_code}")
        
except Exception as e:
    print(f"\n❌ Failed to send log: {e}")

