# Admin Timetable Feature - User Guide

## Overview

The Admin tab now includes a complete timetable/schedule system that tracks which admin/instructor conducted each attendance session. This helps in managing multiple instructors and tracking their classes.

## Key Changes

### 1. **Removed Place from Registration**
- Place is no longer required when registering students
- Students are registered with only **Name** and **USN**
- Place is specified during each attendance session (where it matters)

### 2. **Admin Selection**
- Set the current admin/instructor before taking attendance
- Admin name is saved with each session
- Tracks who conducted which class

### 3. **Admin Timetable View**
- See all sessions organized by admin
- Filter by admin name or date
- View attendance statistics for each session

## Admin Tab Features

### Section 1: Admin Controls

#### Set Current Admin
```
1. Enter admin/instructor name
2. Click "Set as Current Admin"
3. Status shows: "Current Admin: [Name]" in green
4. This admin will be saved with the next session
```

### Section 2: Admin Schedule/Timetable

#### Columns Displayed:

| Column | Description |
|--------|-------------|
| Admin/Instructor | Name of the admin who conducted the session |
| Date | Session date |
| Time | Session time |
| Place | Location of the session |
| Total Students | Number of students in the session |
| Present | Count of present students |
| Late | Count of late students |
| Absent | Count of absent students |

#### Filter Options:

- **Filter by Admin**: Enter admin name (partial match)
- **Filter by Date**: Enter date (YYYY-MM-DD format)
- **Apply Filter**: Show filtered results
- **Clear**: Reset all filters

## Complete Workflow

### Scenario: Professor conducting a lab session

```
STEP 1 - Admin Tab:
- Enter admin name: "Prof. John Smith"
- Click "Set as Current Admin"
- Status: "Current Admin: Prof. John Smith" ✓

STEP 2 - Home Tab:
- Enter Place: "AI Lab - Room 301"
- Set Cutoff: "09:15"
- Start Scanning
- Students get marked
- Finalize Attendance

STEP 3 - Save Session:
- Click "Clear & Save Session"
- Session saved with:
  ✓ Admin: Prof. John Smith
  ✓ Place: AI Lab - Room 301
  ✓ Date & Time: Auto-saved
  ✓ All attendance records

STEP 4 - View Timetable:
- Go to Admin Tab
- See the session in timetable:
  
  Admin           | Date       | Time    | Place        | Total | Present | Late | Absent
  Prof. John Smith| 2025-11-09 | 09:30:15| AI Lab - 301 | 25    | 20      | 3    | 2
```

## Multiple Admins Example

### Morning: Professor A
```
Admin: Prof. Alice Johnson
Place: Lab 1
Time: 9:00 AM
Students: 30
```

### Afternoon: Professor B
```
Admin: Prof. Bob Wilson
Place: Lecture Hall
Time: 2:00 PM
Students: 45
```

### Timetable Shows Both:
```
Admin              | Date       | Time    | Place         | Total | Present
Prof. Alice Johnson| 2025-11-09 | 09:30   | Lab 1         | 30    | 28
Prof. Bob Wilson   | 2025-11-09 | 14:15   | Lecture Hall  | 45    | 42
```

## Use Cases

### 1. Track Individual Admin Performance
```
Filter by Admin: "Prof. Smith"
Result: All sessions conducted by Prof. Smith
```

### 2. View Daily Schedule
```
Filter by Date: 2025-11-09
Result: All sessions on that date with all admins
```

### 3. Find Specific Admin's Class
```
Filter by Admin: "Prof. Alice"
Filter by Date: 2025-11-09
Result: Prof. Alice's sessions on Nov 9
```

### 4. Generate Reports
```
1. Filter as needed
2. View statistics (Present/Late/Absent)
3. Export data includes admin information
```

## Benefits

### For Administrators:
- ✅ Track which instructor conducted each session
- ✅ Monitor attendance patterns per instructor
- ✅ Generate instructor-wise reports
- ✅ Accountability for each session

### For Instructors:
- ✅ See your teaching schedule history
- ✅ Track your classes' attendance rates
- ✅ Identify students who are frequently late/absent
- ✅ Professional record of sessions conducted

### For Students:
- ✅ Know which admin took attendance
- ✅ Clear records of who marked them present/absent
- ✅ Transparency in attendance tracking

## Session Data Structure

### Saved Session Format:
```json
{
    "date": "2025-11-09",
    "time": "09:30:15",
    "place": "AI Lab - Room 301",
    "admin": "Prof. John Smith",
    "session_start": "2025-11-09T09:00:00.000000",
    "records": [
        {
            "name": "Student A",
            "usn": "2jh23AI001",
            "token": "23AI001",
            "timestamp": "2025-11-09T09:10:30.123456",
            "status": "Present"
        }
    ]
}
```

## Important Notes

### Admin Not Set
- If you forget to set admin before saving, it defaults to "Unknown"
- Always set admin before taking attendance
- Admin can be changed between sessions

### Registration Changes
- ❌ Old: Name, USN, **Place** (removed)
- ✅ New: Name, USN only
- Place is session-specific, not student-specific

### Timetable Updates
- Automatically updates when you save a session
- Click "Refresh History" to reload from disk
- Filters apply in real-time

## Tips

1. **Set Admin First**: Before scanning, go to Admin tab and set yourself
2. **Consistent Names**: Use same format (e.g., "Prof. Smith" not "P. Smith")
3. **Filter Regularly**: Use filters to find specific sessions quickly
4. **Check Statistics**: Monitor Present/Late/Absent counts per session
5. **Export with Admin**: Exported CSV/JSON includes admin information

## Common Questions

**Q: What if I forget to set admin?**
A: Session saves with admin = "Unknown". You can't edit it after saving.

**Q: Can I change admin mid-session?**
A: Yes, but only the final admin when you click "Clear & Save" is recorded.

**Q: How do I see all my sessions?**
A: Filter by your admin name in the Admin tab.

**Q: Does admin affect attendance marking?**
A: No, it's just metadata. Attendance works the same regardless of admin.

**Q: Can I have multiple admins per session?**
A: No, each session has one admin. Multiple admins = multiple sessions.

## Export Format

### CSV Export Includes Admin:
```csv
Session Date,Session Time,Place,Admin,Name,USN,Token,Status,Timestamp
2025-11-09,09:30:15,AI Lab,Prof. Smith,John Doe,2jh23AI001,23AI001,Present,2025-11-09T09:10:30
```

### JSON Export Includes Admin:
```json
{
    "admin": "Prof. John Smith",
    "date": "2025-11-09",
    "place": "AI Lab",
    "records": [...]
}
```

## Testing the Feature

```bash
cd /home/Sushruth/Project/Hackathonprj
source venv/bin/activate
python main.py
```

### Test Steps:
1. **Register a student** (only Name & USN needed now)
2. **Go to Admin tab** → Enter your name → "Set as Current Admin"
3. **Go to Home tab** → Enter Place → Start Scanning
4. **Finalize** and **Clear & Save Session**
5. **Go to Admin tab** → See your session in timetable!
6. **Try filters** → Filter by your name or date

Enjoy the new admin tracking system! 🎉
