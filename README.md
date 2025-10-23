# KillBill - Application Log Manager

A modern, beautiful web-based log management system built with FastAPI and vanilla JavaScript. Store and view application logs with rich metadata including request information, exception details, and more.

## 📁 Project Structure

```
killbill/
├── main.py                  # FastAPI app with all endpoints
├── utils.py                 # Utility functions
├── templates/               # Jinja2 templates
│   ├── home.html           # Project management page
│   └── error_logs.html     # Log viewer
├── logs/                    # Project folders with log files
│   ├── project1/
│   │   ├── 2025-10-22T09-28-15-546931.json
│   │   └── 2025-10-22T10-15-30-123456.json
│   └── project2/
│       └── 2025-10-22T11-00-00-000000.json
├── example_send_log.py      # Example of how to send logs
└── requirements.txt
```

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Start the server (default port 8000)
uvicorn main:app --reload

# Or run on a different port
uvicorn main:app --reload --port 8080

# Access the application
http://127.0.0.1:8000/
```

## 🎯 Features

- 📝 **Real-time Log Viewing** - View all your application logs in a beautiful web interface
- 🎯 **Project Organization** - Organize logs by projects
- 🔍 **Search & Filter** - Search logs and filter by log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- 🗑️ **Delete Logs** - Remove individual logs with confirmation
- 📊 **Auto-refresh** - Automatically refreshes logs every 30 seconds
- 🎨 **Beautiful UI** - Modern gradient design with smooth animations
- 🌐 **REST API** - Send logs from any application via HTTP POST
- 📋 **Rich Metadata** - Store request info, user data, GET/POST params, headers, and exception details

## 📡 API Usage

### Send a Log

**Endpoint:** `POST /api/logs`

**Required Fields:**
- `timestamp` - ISO format timestamp (e.g., "2025-10-22T09:28:15.546931")
- `project` - Project name (used for organization)

**Optional Fields:**
- `level` - Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL) - defaults to INFO
- `logger` - Logger name
- `message` - Log message
- `pathname` - File path where log originated
- `lineno` - Line number (can be any type)
- `exc_info` - Exception information (can be object or string)
- `request_method` - HTTP request method (GET, POST, etc.)
- `request_url` - Request URL
- `user` - User identifier
- `GET` - GET parameters (object)
- `POST` - POST parameters (object)
- `headers` - HTTP headers (object)

**Example Request:**
```json
{
  "timestamp": "2025-10-22T09:28:15.546931",
  "level": "INFO",
  "logger": "django.utils.autoreload",
  "message": "Watching for file changes with StatReloader",
  "pathname": "D:\\project\\venv\\Lib\\site-packages\\django\\utils\\autoreload.py",
  "lineno": 668,
  "exc_info": null,
  "request_method": null,
  "request_url": null,
  "user": null,
  "GET": null,
  "POST": null,
  "headers": null,
  "project": "XYZ"
}
```

**Example Response:**
```json
{
  "status": "success",
  "message": "Log saved to logs/XYZ/2025-10-22T09-28-15-546931.json",
  "filename": "2025-10-22T09-28-15-546931.json",
  "project": "XYZ"
}
```

### Python Example

```python
import requests
from datetime import datetime

# Basic log
log_data = {
    "timestamp": datetime.now().isoformat(),
    "level": "INFO",
    "logger": "my.app",
    "message": "Application started successfully",
    "pathname": "/path/to/file.py",
    "lineno": 42,
    "exc_info": None,
    "request_method": None,
    "request_url": None,
    "user": None,
    "GET": None,
    "POST": None,
    "headers": None,
    "project": "my-project"
}

response = requests.post("http://127.0.0.1:8000/api/logs", json=log_data)
print(response.json())

# Log with request information and exception
error_log = {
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
    "project": "my-project"
}

response = requests.post("http://127.0.0.1:8000/api/logs", json=error_log)
print(response.json())
```

See `example_send_log.py` for more examples.

## 📡 All API Endpoints

### Project Management
- `GET /` - Home page with project list
- `GET /api/projects` - List all projects
- `POST /api/projects` - Create a new project
  - Body: `{"name": "project-name"}`
- `DELETE /api/projects/{project_name}` - Delete a project

### Log Management
- `GET /logs-viewer/{project_name}` - View logs for a specific project (web UI)
- `GET /api/logs/{project_name}` - Get all logs for a project (JSON)
- `GET /api/logs/{project_name}/{log_filename}` - Get a specific log by filename
- `POST /api/logs` - Create a new log entry
- `DELETE /api/logs/{project_name}/{log_filename}` - Delete a specific log
- `GET /api/logs/{project_name}/filter/{level}` - Filter logs by level

## 📊 Log Levels & Colors

The system supports standard Python logging levels:
- 🔍 **DEBUG** - Gray - Detailed diagnostic information
- ℹ️ **INFO** - Blue - General informational messages
- ⚠️ **WARNING** - Orange - Warning messages
- ❌ **ERROR** - Red - Error messages
- 🚨 **CRITICAL** - Purple - Critical errors

## 🎨 UI Features

### Home Page
- Create and manage projects
- View all projects with log counts
- Delete projects with confirmation
- Beautiful card-based design

### Log Viewer
- Real-time log display
- Search functionality
- Filter by log level
- Color-coded log levels
- Auto-refresh every 30 seconds
- Delete individual logs
- Display request information
- Display exception details
- Display GET/POST parameters
- Display HTTP headers

## 🔧 File Storage

Logs are stored as JSON files in the `logs/{project_name}/` directory. Each log file is named using the timestamp (sanitized for filesystem compatibility):

**Format:** `{timestamp}.json`  
**Example:** `2025-10-22T09-28-15-546931.json`

The timestamp colons (`:`) and dots (`.`) are replaced with hyphens (`-`) to make them filesystem-safe.

## 🔧 Technical Stack

- **Backend**: FastAPI 0.119.0
- **Templates**: Jinja2 3.1.6
- **Frontend**: HTML, CSS, JavaScript (Vanilla)
- **Storage**: JSON files
- **Python**: 3.8+

## 💡 Usage Example

1. **Start the server:**
   ```bash
   uvicorn main:app --reload
   ```

2. **Open your browser:** http://127.0.0.1:8000/

3. **Create a project:** Enter "my-webapp" and click Create

4. **Send logs from your application:**
   ```python
   import requests
   from datetime import datetime
   
   requests.post("http://127.0.0.1:8000/api/logs", json={
       "timestamp": datetime.now().isoformat(),
       "level": "INFO",
       "logger": "myapp",
       "message": "User logged in",
       "pathname": "/app/auth.py",
       "lineno": 42,
       "exc_info": None,
       "request_method": "POST",
       "request_url": "/login",
       "user": "user@example.com",
       "GET": None,
       "POST": {"username": "user"},
       "headers": {"User-Agent": "Mozilla/5.0"},
       "project": "my-webapp"
   })
   ```

5. **View logs:** Navigate to your project and see all logs in real-time

## 📝 Notes

- Project names can contain letters, numbers, hyphens, and underscores
- Deleting a project removes all its log files
- Each project is a separate folder in the `logs` directory
- Log files are named with timestamps for easy identification
- The system automatically creates project directories when logs are sent
- All times should be in ISO 8601 format

## 🔒 Security Note

This is a development/internal tool. For production use:
- Add authentication
- Implement rate limiting
- Add CORS configuration
- Secure file access
- Add input validation
- Implement log rotation

## 📄 License

MIT License
