import os
import json
from typing import Dict, Any, Optional, Tuple

LOG_DIR = "logs"


def save_error_log(error_data: Dict[str, Any], error_hash: str, project_name: Optional[str] = None) -> Tuple[str, str]:
    """
    Save error log to JSON file with deduplication.
    
    Args:
        error_data: The error log data dictionary
        error_hash: Unique hash for the error
        project_name: Optional project name for folder organization
        
    Returns:
        Tuple of (status, message) where status is 'success', 'duplicate', or 'error'
    """
    try:
        # Create project directory if it doesn't exist
        if project_name:
            project_dir = os.path.join(LOG_DIR, project_name)
        else:
            project_dir = LOG_DIR
            
        os.makedirs(project_dir, exist_ok=True)
        
        # Check if log already exists (deduplication)
        log_file = os.path.join(project_dir, f"{error_hash}.json")
        if os.path.exists(log_file):
            return "duplicate", f"Error log already exists: {log_file}"
        
        # Save the error data as JSON
        with open(log_file, 'w', encoding='utf-8') as f:
            json.dump(error_data, f, indent=2, ensure_ascii=False)
        
        return "success", f"Error log saved to {log_file}"
        
    except Exception as e:
        return "error", f"Failed to save error log: {str(e)}"


def get_log_file_path(error_hash: str, project_name: Optional[str] = None) -> str:
    """Get the file path for a specific error log."""
    if project_name:
        project_dir = os.path.join(LOG_DIR, project_name)
    else:
        project_dir = LOG_DIR
        
    return os.path.join(project_dir, f"{error_hash}.json")


def log_exists(error_hash: str, project_name: Optional[str] = None) -> bool:
    """Check if a log file already exists."""
    log_file = get_log_file_path(error_hash, project_name)
    return os.path.exists(log_file)
