
import json
import csv
from datetime import datetime

DATA_DIR = "data"
REGISTERED_DEVICES_FILE = f"{DATA_DIR}/registered_devices.json"
ATTENDANCE_HISTORY_FILE_JSON = f"{DATA_DIR}/attendance_history.json"
ATTENDANCE_SESSIONS_FILE = f"{DATA_DIR}/attendance_sessions.json"  # Session-based storage

def setup_data_directory():
    import os
    os.makedirs(DATA_DIR, exist_ok=True)

def load_registered_devices():
    """Loads registered devices from a JSON file."""
    setup_data_directory()
    try:
        with open(REGISTERED_DEVICES_FILE, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

def save_registered_devices(devices):
    """Saves registered devices to a JSON file."""
    setup_data_directory()
    with open(REGISTERED_DEVICES_FILE, "w") as f:
        json.dump(devices, f, indent=4)

def load_attendance_history():
    """Loads attendance session history from a JSON file."""
    setup_data_directory()
    try:
        with open(ATTENDANCE_SESSIONS_FILE, "r") as f:
            data = json.load(f)
            # Ensure it's a list
            if isinstance(data, list):
                return data
            else:
                return []
    except (FileNotFoundError, json.JSONDecodeError):
        # Try to load old format for migration
        try:
            with open(ATTENDANCE_HISTORY_FILE_JSON, "r") as f:
                old_data = json.load(f)
                if old_data and isinstance(old_data, list):
                    print("Found old format attendance data - will be migrated on next save")
                    # Create a single session from old data
                    if old_data:
                        migrated_session = {
                            "date": "Migrated",
                            "time": "00:00:00",
                            "place": "Legacy Data",
                            "session_start": datetime.now().isoformat(),
                            "records": []
                        }
                        for record in old_data:
                            if "token" not in record and "usn" in record:
                                record["token"] = record["usn"][-7:] if len(record["usn"]) >= 7 else record["usn"]
                            migrated_session["records"].append(record)
                        return [migrated_session]
        except (FileNotFoundError, json.JSONDecodeError):
            pass
        return []

def save_attendance_history(sessions):
    """Saves attendance sessions to a JSON file."""
    setup_data_directory()
    with open(ATTENDANCE_SESSIONS_FILE, "w") as f:
        json.dump(sessions, f, indent=4)

def save_current_session(session_data):
    """Saves a completed attendance session to history."""
    sessions = load_attendance_history()
    sessions.append(session_data)
    save_attendance_history(sessions)
    return True

def export_to_csv(sessions, filename=None):
    """Exports attendance sessions to a CSV file."""
    setup_data_directory()
    if not sessions:
        return False
    
    if filename is None:
        filename = f"{DATA_DIR}/attendance_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    
    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        # Write headers
        writer.writerow(["Session Date", "Session Time", "Place", "Name", "USN", "Token", "Status", "Timestamp"])
        
        # Write data
        for session in sessions:
            session_date = session.get("date", "N/A")
            session_time = session.get("time", "N/A")
            place = session.get("place", "N/A")
            
            for record in session.get("records", []):
                writer.writerow([
                    session_date,
                    session_time,
                    place,
                    record.get("name", ""),
                    record.get("usn", ""),
                    record.get("token", ""),
                    record.get("status", ""),
                    record.get("timestamp", "")
                ])
    
    return filename

def export_to_json(sessions, filename=None):
    """Exports attendance sessions to a JSON file."""
    setup_data_directory()
    if not sessions:
        return False
    
    if filename is None:
        filename = f"{DATA_DIR}/attendance_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    with open(filename, "w") as f:
        json.dump(sessions, f, indent=4)
    
    return filename

def register_device(devices, name, usn):
    """Registers a new device."""
    if len(usn) < 7:
        raise ValueError("USN must be at least 7 characters long.")
    
    token = usn[-7:]
    
    if token in devices:
        raise ValueError(f"A device with USN/token {usn} is already registered.")

    # In a real app, you'd get the device_name and device_id from a BLE scan.
    # For now, we'll use placeholders.
    device_name = f"Device_{token}"
    device_id = f"00:11:22:33:44:{token[:2]}:{token[2:4]}"

    new_device = {
        "name": name,
        "usn": usn,
        "token": token,
        "device_name": device_name,
        "device_id": device_id,
        "registration_time": datetime.now().isoformat()
    }
    devices[token] = new_device
    save_registered_devices(devices)
    return token, new_device

def delete_device(devices, token):
    """Deletes a device from the registered devices."""
    if token in devices:
        del devices[token]
        save_registered_devices(devices)
        return True
    return False
