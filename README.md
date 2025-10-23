# CrashPad - Application Log Manager

A modern, beautiful web-based log management system built with FastAPI and vanilla JavaScript. Store and view application logs with rich metadata including request information, exception details, and more.

## 📁 Project Structure

```
crashpad/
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

- 📝 **Log Viewing** - View all your application logs in a beautiful web interface
- 🎯 **Project Organization** - Organize logs by projects
- 🔍 **Search & Filter** - Search logs and filter by log level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
- 🗑️ **Delete Logs** - Remove individual logs with confirmation
- 🔄 **Manual Refresh** - Refresh logs on demand with a single click
- 🎨 **Beautiful UI** - Modern gradient design with smooth animations
- 🌐 **REST API** - Send logs from any application via HTTP POST
- 📋 **Rich Metadata** - Store code snapshots, exception details, request info, and user data

## 📡 API Usage

### Send a Log

**Endpoint:** `POST /api/logs`

**Required Fields:**
- `timestamp` - ISO format timestamp (e.g., "2025-10-23T09:56:17.689713")
- `project` - Project name (used for organization)

**Optional Fields:**
- `level` - Log level (DEBUG, INFO, WARNING, ERROR, CRITICAL) - defaults to INFO
- `message` - Log message
- `code_snapshot` - Object containing:
  - `file` - Filename (e.g., "views.py")
  - `pathname` - Full file path
  - `function` - Function name where error occurred
  - `error_line` - Line number where error occurred
  - `code` - Array of code lines with context:
    - `line_number` - Line number
    - `content` - Code content
    - `is_error_line` - Boolean indicating error line
- `exc_info` - Exception information (string with traceback)
- `request` - Object containing:
  - `method` - HTTP request method (GET, POST, etc.)
  - `url` - Request URL
  - `user` - User identifier

**Example Request:**
```json
{
  "timestamp": "2025-10-23T09:56:17.689713",
  "level": "ERROR",
  "message": "Internal Server Error: /common/heads/",
  "code_snapshot": {
    "file": "views.py",
    "pathname": "D:\\rnd\\_\\kazi\\kazi-rich-account-be\\apps\\common\\views.py",
    "function": "list",
    "error_line": 72,
    "code": [
      {
        "line_number": 68,
        "content": "    def get_exception_handler(self):",
        "is_error_line": false
      },
      {
        "line_number": 72,
        "content": "        10/0",
        "is_error_line": true
      },
      {
        "line_number": 73,
        "content": "        page = self.paginate_queryset(self.filter_queryset(self.get_queryset()))",
        "is_error_line": false
      }
    ]
  },
  "exc_info": "ZeroDivisionError: division by zero\n\n--- Traceback (most recent call last) ---\n  File \"views.py\", line 72, in list\n    10/0",
  "request": {
    "method": "GET",
    "url": "http://127.0.0.1:8000/common/heads/",
    "user": "admin"
  },
  "project": "XYZ"
}
```

**Example Response:**
```json
{
  "status": "success",
  "message": "Log saved to logs/XYZ/2025-10-23T09-56-17-689713.json",
  "filename": "2025-10-23T09-56-17-689713.json",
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
    "message": "Application started successfully",
    "code_snapshot": {
        "file": "app.py",
        "pathname": "/path/to/app.py",
        "function": "main",
        "error_line": 42,
        "code": [
            {"line_number": 40, "content": "def main():", "is_error_line": False},
            {"line_number": 41, "content": "    # Start application", "is_error_line": False},
            {"line_number": 42, "content": "    app.run()", "is_error_line": True}
        ]
    },
    "request": {
        "method": "GET",
        "url": "/",
        "user": "system"
    },
    "project": "my-project"
}

response = requests.post("http://127.0.0.1:8000/api/logs", json=log_data)
print(response.json())

# Log with exception and code snapshot
error_log = {
    "timestamp": datetime.now().isoformat(),
    "level": "ERROR",
    "message": "Internal Server Error: /api/users/",
    "code_snapshot": {
        "file": "views.py",
        "pathname": "D:\\myproject\\views.py",
        "function": "get_user",
        "error_line": 45,
        "code": [
            {"line_number": 43, "content": "def get_user(user_id):", "is_error_line": False},
            {"line_number": 44, "content": "    if not user_id:", "is_error_line": False},
            {"line_number": 45, "content": "        raise ValueError('Invalid user ID')", "is_error_line": True},
            {"line_number": 46, "content": "    return User.objects.get(id=user_id)", "is_error_line": False}
        ]
    },
    "exc_info": "ValueError: Invalid user ID\n\nTraceback (most recent call last):\n  File \"views.py\", line 45, in get_user\n    raise ValueError('Invalid user ID')",
    "request": {
        "method": "POST",
        "url": "/api/users/",
        "user": "john@example.com"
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
- Beautiful log display with code snapshots
- Search functionality
- Filter by log level
- Color-coded log levels
- Manual refresh on demand
- Delete individual logs
- Display code snapshots with error highlighting
- Display request information
- Display full exception tracebacks
- Collapsible sections for easy navigation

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
       "message": "User logged in",
       "code_snapshot": {
           "file": "auth.py",
           "pathname": "/app/auth.py",
           "function": "login",
           "error_line": 42,
           "code": [
               {"line_number": 40, "content": "def login(request):", "is_error_line": False},
               {"line_number": 42, "content": "    user.login()", "is_error_line": True}
           ]
       },
       "request": {
           "method": "POST",
           "url": "/login",
           "user": "user@example.com"
       },
       "project": "my-webapp"
   })
   ```

5. **View logs:** Navigate to your project and see all logs with beautiful code snapshots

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
