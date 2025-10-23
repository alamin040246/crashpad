from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
import os
import json
import glob
import shutil
from pydantic import BaseModel


app = FastAPI(title="Log Manager", version="2.0.0")

# Setup templates directory
templates = Jinja2Templates(directory="templates")

LOG_DIR = "logs"


# Pydantic models
class ProjectCreate(BaseModel):
    name: str


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with project management"""
    return templates.TemplateResponse("home.html", {"request": request})


@app.get("/{project_name}")
async def check_project_exists(project_name: str, request: Request):
    """Check if a project exists and return URL and project name"""
    try:
        project_path = os.path.join(LOG_DIR, project_name)

        if not os.path.exists(project_path) or not os.path.isdir(project_path):
            raise HTTPException(
                status_code=404, detail=f"Project '{project_name}' not found"
            )

        # Get base URL from request
        base_url = f"{request.url.scheme}://{request.url.netloc}"

        return {
            "exists": True,
            "project_name": project_name,
            "url": base_url,
            "message": f"Project '{project_name}' exists",
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error checking project: {str(e)}")


@app.get("/api/projects")
async def list_projects():
    """List all projects (folders in logs directory)"""
    try:
        os.makedirs(LOG_DIR, exist_ok=True)

        # Get all directories in logs folder
        projects = []
        for item in os.listdir(LOG_DIR):
            item_path = os.path.join(LOG_DIR, item)
            if os.path.isdir(item_path):
                # Count JSON files in project folder
                log_files = glob.glob(os.path.join(item_path, "*.json"))
                projects.append(
                    {"name": item, "log_count": len(log_files), "path": item_path}
                )

        # Sort by name
        projects.sort(key=lambda x: x["name"])

        return {"total": len(projects), "projects": projects}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing projects: {str(e)}")


@app.post("/api/projects")
async def create_project(project: ProjectCreate):
    """Create a new project (folder in logs directory)"""
    try:
        # Validate project name
        if not project.name or not project.name.strip():
            raise HTTPException(status_code=400, detail="Project name cannot be empty")

        # Create project directory
        project_path = os.path.join(LOG_DIR, project.name)

        if os.path.exists(project_path):
            raise HTTPException(
                status_code=400, detail=f"Project '{project.name}' already exists"
            )

        os.makedirs(project_path, exist_ok=True)

        return {
            "message": f"Project '{project.name}' created successfully",
            "name": project.name,
            "path": project_path,
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating project: {str(e)}")


@app.delete("/api/projects/{project_name}")
async def delete_project(project_name: str):
    """Delete a project (remove folder from logs directory)"""
    try:
        project_path = os.path.join(LOG_DIR, project_name)

        if not os.path.exists(project_path):
            raise HTTPException(
                status_code=404, detail=f"Project '{project_name}' not found"
            )

        if not os.path.isdir(project_path):
            raise HTTPException(
                status_code=400, detail=f"'{project_name}' is not a valid project"
            )

        # Delete the directory and all its contents
        shutil.rmtree(project_path)

        return {
            "message": f"Project '{project_name}' deleted successfully",
            "name": project_name,
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting project: {str(e)}")


@app.get("/api/logs/{project_name}", response_class=JSONResponse)
async def get_project_logs(project_name: str):
    """Get all error logs for a specific project"""
    try:
        project_path = os.path.join(LOG_DIR, project_name)

        if not os.path.exists(project_path):
            raise HTTPException(
                status_code=404, detail=f"Project '{project_name}' not found"
            )

        log_files = glob.glob(os.path.join(project_path, "*.json"))
        logs = []

        for log_file in log_files:
            try:
                with open(log_file, "r", encoding="utf-8") as f:
                    log_data = json.load(f)
                    log_data["filename"] = os.path.basename(log_file)
                    logs.append(log_data)
            except Exception as e:
                print(f"Error reading {log_file}: {e}")
                continue

        # Sort by timestamp (newest first)
        logs.sort(key=lambda x: x.get("timestamp", ""), reverse=True)

        return {"project": project_name, "total": len(logs), "logs": logs}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading logs: {str(e)}")


@app.get("/api/logs/{project_name}/{log_filename}", response_class=JSONResponse)
async def get_log_by_filename(project_name: str, log_filename: str):
    """Get a specific log by filename in a project"""
    log_file = os.path.join(LOG_DIR, project_name, f"{log_filename}.json")

    if not os.path.exists(log_file):
        raise HTTPException(status_code=404, detail="Log file not found")

    try:
        with open(log_file, "r", encoding="utf-8") as f:
            log_data = json.load(f)
            log_data["filename"] = os.path.basename(log_file)
            log_data["project"] = project_name
            return log_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error reading log: {str(e)}")


@app.get("/api/logs/{project_name}/filter/{level}", response_class=JSONResponse)
async def get_logs_by_level(project_name: str, level: str):
    """Filter logs by level in a specific project"""
    try:
        project_path = os.path.join(LOG_DIR, project_name)

        if not os.path.exists(project_path):
            raise HTTPException(
                status_code=404, detail=f"Project '{project_name}' not found"
            )

        log_files = glob.glob(os.path.join(project_path, "*.json"))
        filtered_logs = []

        for log_file in log_files:
            try:
                with open(log_file, "r", encoding="utf-8") as f:
                    log_data = json.load(f)
                    if log_data.get("level") == level:
                        log_data["filename"] = os.path.basename(log_file)
                        filtered_logs.append(log_data)
            except Exception as e:
                continue

        filtered_logs.sort(key=lambda x: x.get("timestamp", ""), reverse=True)

        return {
            "project": project_name,
            "level": level,
            "total": len(filtered_logs),
            "logs": filtered_logs,
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error filtering logs: {str(e)}")


@app.get("/logs-viewer/{project_name}", response_class=HTMLResponse)
async def logs_viewer(request: Request, project_name: str):
    """Render the HTML logs viewer for a specific project"""
    # Check if project exists
    project_path = os.path.join(LOG_DIR, project_name)

    if not os.path.exists(project_path):
        raise HTTPException(
            status_code=404, detail=f"Project '{project_name}' not found"
        )

    return templates.TemplateResponse(
        "error_logs.html", {"request": request, "project_name": project_name}
    )


@app.post("/api/logs")
async def create_log(log: dict):
    """Create a new log entry - only timestamp and project are required"""
    try:
        # Create project directory if it doesn't exist
        project_dir = os.path.join(LOG_DIR, log["project"])
        os.makedirs(project_dir, exist_ok=True)

        # Convert Pydantic model to dict
        log_data = log

        # Generate filename from timestamp (sanitize for filesystem)
        # Replace : and . with - to make it filesystem-safe
        safe_timestamp = log["timestamp"].replace(":", "-").replace(".", "-")
        filename = f"{safe_timestamp}.json"
        log_file = os.path.join(project_dir, filename)

        # Save the log data as JSON
        with open(log_file, "w", encoding="utf-8") as f:
            json.dump(log_data, f, indent=2, ensure_ascii=False)

        return {
            "status": "success",
            "message": f"Log saved to {log_file}",
            "filename": filename,
            "project": log["project"],
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error creating log: {str(e)}")


@app.delete("/api/logs/{project_name}/{log_filename}")
async def delete_log(project_name: str, log_filename: str):
    """Delete a specific log by filename in a project"""
    try:
        # Remove .json extension if provided
        if not log_filename.endswith(".json"):
            log_filename = f"{log_filename}.json"

        log_file = os.path.join(LOG_DIR, project_name, log_filename)

        if not os.path.exists(log_file):
            raise HTTPException(
                status_code=404, detail=f"Log file '{log_filename}' not found"
            )

        # Delete the log file
        os.remove(log_file)

        return {
            "message": f"Log '{log_filename}' deleted successfully",
            "project": project_name,
            "filename": log_filename,
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting log: {str(e)}")
