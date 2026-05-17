# Clear & Save Session Feature - Quick Guide

## What Changed?

The app now uses **session-based attendance** instead of a single continuous history.

## Key Changes

### 1. **Current Attendance (Home Tab)**
- Shows ONLY the current session
- Temporary - not saved until you click "Clear & Save Session"
- Can be cleared and restarted for each class/event

### 2. **Place Field**
- New field to specify location (e.g., "Lab 1", "Room 204")
- Helps organize sessions in history
- Optional but recommended

### 3. **Clear & Save Session Button** 🆕
- **Purple button** at the bottom
- Saves current attendance to permanent history
- Clears current display for next session
- Resets cutoff time and place

### 4. **History Tab**
- Now shows sessions grouped by date, time, and place
- Each row shows:
  - Session Date
  - Session Time  
  - Place
  - Student Name
  - USN
  - Token
  - Status
  - Timestamp

### 5. **Export Functions**
- Creates timestamped files (no overwriting)
- Includes all session metadata
- Format: `attendance_export_20251108_125430.csv`

## Quick Workflow

```
1. Enter Place: "Lab 1"
2. Set Cutoff: "09:15" → Click "Set Cutoff"
3. Click "Start Scanning"
4. (Students get marked)
5. Click "Finalize Attendance" (marks absent)
6. Click "Clear & Save Session" ← NEW STEP
7. Ready for next session!
```

## Benefits

✅ Multiple sessions per day (morning lab + afternoon lecture)
✅ Each session is independent  
✅ No confusion between different classes  
✅ Clean separation of current vs past data  
✅ Better organized history  
✅ Prevents accidental data loss  

## Important Notes

⚠️ **Current attendance is NOT automatically saved**
- You MUST click "Clear & Save Session" to save
- If you close the app, unsaved attendance is lost

⚠️ **History cannot be edited**
- Once saved, sessions are permanent
- Make sure data is correct before saving

✅ **Students can attend multiple sessions per day**
- Same student can be in morning AND afternoon session
- Each session is separate

## Example

### Morning Session
```
Place: AI Lab
Time: 9:00 AM
Students: 3 present, 1 late, 1 absent
→ Click "Clear & Save Session"
```

### Afternoon Session  
```
Place: Lecture Hall
Time: 2:00 PM
Students: 5 present
→ Click "Clear & Save Session"
```

### History Shows Both:
```
Date       | Time    | Place        | Name       | Status
-----------|---------|--------------|------------|--------
2025-11-08 | 09:30   | AI Lab       | John Doe   | Present
2025-11-08 | 09:30   | AI Lab       | Jane Smith | Late
2025-11-08 | 14:15   | Lecture Hall | John Doe   | Present
2025-11-08 | 14:15   | Lecture Hall | Bob Johnson| Present
```

## Files Created

```
data/
├── attendance_sessions.json           ← All saved sessions
├── attendance_export_20251108_125430.csv   ← CSV export
└── attendance_export_20251108_125430.json  ← JSON export
```

## Test It Out

1. **Register a student** (if not already done)
2. **Enter Place**: "Test Lab"
3. **Click "Start Scanning"** (simulator will find devices)
4. **Click "Finalize Attendance"**
5. **Click "Clear & Save Session"** ← New button!
6. **Go to History tab** - see your saved session
7. **Click "Export to CSV"** - get a timestamped file

## Run the App

```bash
cd /home/Sushruth/Project/Hackathonprj
source venv/bin/activate
python main.py
```

Enjoy the new session-based attendance system! 🎉
