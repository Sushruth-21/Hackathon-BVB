# Session-Based Attendance Management

## Overview

The attendance system now uses **session-based management**, separating current attendance from historical records. Each session represents a unique attendance period (class, event, etc.) with its own time, place, and records.

## Key Concepts

### Current Session (Home Tab)
- **Temporary**: Shows only the current attendance being taken
- **Independent**: Not connected to past history
- **Editable**: Can mark Present/Late/Absent before saving

### History (History Tab)
- **Permanent**: Saved sessions organized by date, time, and place
- **Read-only**: Past records cannot be modified
- **Exportable**: Can export all sessions to CSV/JSON

## New Features

### 1. **Session Place Field**
- Set the location for the current session (e.g., "Lab 1", "Room 204", "Main Hall")
- Appears in history for easy identification
- Optional but recommended

### 2. **Clear & Save Session Button**
- **Purple button** in the attendance controls
- Saves current session to permanent history
- Clears the current attendance display
- Resets all session settings (cutoff time, place, etc.)

### 3. **Enhanced History View**
- **Session Date**: Date the session was saved
- **Session Time**: Time the session was saved
- **Place**: Location where attendance was taken
- **Individual Records**: Name, USN, Token, Status, Timestamp for each student
- Sessions are grouped and sorted chronologically

### 4. **Improved Export Functions**
- **Timestamped Files**: Exports include date/time in filename
- **Session Data**: CSV/JSON exports include session metadata
- **Multiple Sessions**: All sessions exported in one file

## Workflow

### Complete Attendance Workflow

```
1. Set Place:
   Enter "Lab 1" in Place field

2. Set Cutoff Time (Optional):
   Enter "09:15" → Click "Set Cutoff"

3. Start Scanning:
   Click "Start Scanning"
   - Students detected → Marked Present/Late

4. Mark Manual Attendance (Optional):
   Enter USN → Click "Mark Manually"

5. Finalize:
   Click "Finalize Attendance"
   - Non-scanned students → Marked Absent

6. Save Session:
   Click "Clear & Save Session"
   - Session saved to history
   - Current attendance cleared
   - Ready for next session
```

## Example Usage

### Scenario: Morning Lab Session

```
Time: 9:00 AM
Place: AI Lab - Room 301
Cutoff: 9:15 AM

CURRENT SESSION (Home Tab):
┌─────────────┬──────────────┬────────┬──────────┐
│ Name        │ USN          │ Token  │ Status   │
├─────────────┼──────────────┼────────┼──────────┤
│ John Doe    │ 2jh23AI001   │ 23AI001│ Present  │ (9:10 AM - Green)
│ Jane Smith  │ 2jh23AI002   │ 23AI002│ Late     │ (9:20 AM - Yellow)
│ Bob Johnson │ 2jh23CS015   │ 23CS015│ Absent   │ (Finalized - Red)
└─────────────┴──────────────┴────────┴──────────┘

Click "Clear & Save Session"

HISTORY (History Tab):
┌────────────┬──────────┬──────────────┬─────────────┬──────────────┬────────┬─────────┬───────────────────┐
│ Date       │ Time     │ Place        │ Name        │ USN          │ Token  │ Status  │ Timestamp         │
├────────────┼──────────┼──────────────┼─────────────┼──────────────┼────────┼─────────┼───────────────────┤
│ 2025-11-08 │ 09:30:15 │ AI Lab - 301 │ John Doe    │ 2jh23AI001   │ 23AI001│ Present │ 2025-11-08T09:10..│
│ 2025-11-08 │ 09:30:15 │ AI Lab - 301 │ Jane Smith  │ 2jh23AI002   │ 23AI002│ Late    │ 2025-11-08T09:20..│
│ 2025-11-08 │ 09:30:15 │ AI Lab - 301 │ Bob Johnson │ 2jh23CS015   │ 23CS015│ Absent  │ 2025-11-08T09:30..│
└────────────┴──────────┴──────────────┴─────────────┴──────────────┴────────┴─────────┴───────────────────┘
```

### Multiple Sessions in One Day

```
SESSION 1 - Morning Lab (9:00 AM):
- Place: AI Lab - Room 301
- 3 students attended

SESSION 2 - Afternoon Lecture (2:00 PM):
- Place: Lecture Hall B
- 5 students attended

HISTORY shows both sessions separately:
┌────────────┬──────────┬─────────────────┬─────────────┐
│ Date       │ Time     │ Place           │ Name        │
├────────────┼──────────┼─────────────────┼─────────────┤
│ 2025-11-08 │ 09:30:15 │ AI Lab - 301    │ John Doe    │
│ 2025-11-08 │ 09:30:15 │ AI Lab - 301    │ Jane Smith  │
│ 2025-11-08 │ 14:15:42 │ Lecture Hall B  │ John Doe    │
│ 2025-11-08 │ 14:15:42 │ Lecture Hall B  │ Alice Brown │
└────────────┴──────────┴─────────────────┴─────────────┘
```

## Data Storage

### Current Session (In Memory)
```python
# While taking attendance - NOT saved to disk
current_session = [
    {
        "name": "John Doe",
        "usn": "2jh23AI001",
        "token": "23AI001",
        "timestamp": "2025-11-08T09:10:30.123456",
        "status": "Present"
    },
    # ... more records
]
```

### Saved Sessions (Permanent)
```json
// data/attendance_sessions.json
[
    {
        "date": "2025-11-08",
        "time": "09:30:15",
        "place": "AI Lab - Room 301",
        "session_start": "2025-11-08T09:00:00.000000",
        "records": [
            {
                "name": "John Doe",
                "usn": "2jh23AI001",
                "token": "23AI001",
                "timestamp": "2025-11-08T09:10:30.123456",
                "status": "Present"
            },
            {
                "name": "Jane Smith",
                "usn": "2jh23AI002",
                "token": "23AI002",
                "timestamp": "2025-11-08T09:20:15.789012",
                "status": "Late"
            }
        ]
    }
]
```

### Exported CSV
```csv
Session Date,Session Time,Place,Name,USN,Token,Status,Timestamp
2025-11-08,09:30:15,AI Lab - Room 301,John Doe,2jh23AI001,23AI001,Present,2025-11-08T09:10:30.123456
2025-11-08,09:30:15,AI Lab - Room 301,Jane Smith,2jh23AI002,23AI002,Late,2025-11-08T09:20:15.789012
2025-11-08,14:15:42,Lecture Hall B,Alice Brown,2jh23EC025,23EC025,Present,2025-11-08T14:05:10.456789
```

## Benefits

### 1. **Session Isolation**
- Each class/event is independent
- No confusion between different attendance periods
- Can run multiple sessions per day

### 2. **Clean Workflow**
- Clear separation between "taking attendance" and "viewing history"
- Easy to start fresh for each session
- No accidental modifications to past data

### 3. **Better Organization**
- History organized by date, time, and place
- Easy to find specific sessions
- Chronological ordering

### 4. **Flexible Exporting**
- Export all sessions together
- Timestamped filenames prevent overwriting
- Includes session metadata for context

### 5. **No Duplicates**
- Students can only be marked once per session
- Prevents duplicate entries within a session
- Same student can attend multiple sessions per day

## Tips

1. **Always Set Place**: Makes history more useful and organized
2. **Save Sessions Regularly**: Don't lose data - save after each class
3. **Set Cutoff Before Scanning**: Ensures accurate Present/Late marking
4. **Finalize Before Saving**: Mark absent students before saving session
5. **Export Periodically**: Create backups of your attendance data

## File Structure

```
data/
├── registered_devices.json      # Student registrations
├── attendance_sessions.json     # All saved sessions
├── attendance_export_YYYYMMDD_HHMMSS.csv   # CSV exports
└── attendance_export_YYYYMMDD_HHMMSS.json  # JSON exports
```

## Common Questions

**Q: Can I edit past sessions?**
A: No, once saved to history, sessions are permanent. Make sure attendance is correct before saving.

**Q: What happens if I don't save a session?**
A: The data is lost when you close the app. Always use "Clear & Save Session" before exiting.

**Q: Can I delete a session from history?**
A: Not through the GUI. You can manually edit `attendance_sessions.json` if needed.

**Q: Will current attendance be lost if I crash?**
A: Yes, current session is in memory only. Save frequently to prevent data loss.

**Q: Can the same student be marked twice in one day?**
A: Yes, if they're in different sessions (different times/places). Each session is independent.

## Keyboard Shortcuts

- **None currently implemented**
- Future enhancement: Ctrl+S to quick-save session

## Version Compatibility

This session-based system replaces the old flat attendance history:
- Old: Single list of all attendance records
- New: Organized sessions with metadata

Old data is not automatically migrated. Export your old data before upgrading if needed.
