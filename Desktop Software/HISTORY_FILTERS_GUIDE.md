# History Filter Feature - User Guide

## New Features Added

### 1. **Filter Options**
The History tab now has powerful filtering capabilities to help you find specific attendance records.

#### Available Filters:

- **Date Filter**: Find sessions from a specific date (YYYY-MM-DD format)
  - Example: "2025-11-08"
  
- **Place Filter**: Search for sessions at a specific location
  - Example: "Lab 1", "Room 204"
  - Partial matching supported (case-insensitive)
  
- **Status Filter**: Show only specific attendance statuses
  - Options: All, Present, Late, Absent
  - Default: All

### 2. **Filter Controls**

- **Apply Filters** button: Applies the current filter settings
- **Clear Filters** button: Resets all filters and shows all records
- **Refresh History** button: Reloads data from disk (useful after saving sessions)

## How to Use Filters

### Example 1: Find All Sessions from a Specific Date

```
1. Go to History tab
2. Enter date in "Date" field: 2025-11-08
3. Click "Apply Filters"
4. View all sessions from that date
```

### Example 2: Find Sessions at a Specific Place

```
1. Enter place name: Lab 1
2. Click "Apply Filters"
3. See all records from "Lab 1"
```

### Example 3: Find All Late Attendees

```
1. Select "Late" from Status dropdown
2. Click "Apply Filters"
3. View only students marked as Late
```

### Example 4: Combine Filters

```
1. Date: 2025-11-08
2. Place: Lab 1
3. Status: Absent
4. Click "Apply Filters"
5. Result: Students who were absent in Lab 1 on Nov 8
```

### Clear Filters

```
Click "Clear Filters" to:
- Reset all filter fields
- Show all records again
```

## History Display Features

### Columns Shown:

| Column | Description |
|--------|-------------|
| Session Date | Date when session was saved |
| Session Time | Time when session was saved |
| Place | Location of the session |
| Name | Student name |
| USN | University Seat Number |
| Token | 7-character token extracted from USN |
| Status | Present / Late / Absent |
| Mark Time | Exact timestamp when marked |

### Grouping

Records are automatically grouped by session:
- All records from the same session appear together
- Sessions are sorted chronologically
- Easy to identify different sessions by date/time/place

## Complete Workflow Example

### Morning Lab Session (9:00 AM)

```
1. HOME TAB:
   - Place: "AI Lab - Room 301"
   - Cutoff: "09:15"
   - Start Scanning
   - Finalize Attendance
   - Click "Clear & Save Session"

2. HISTORY TAB:
   - Click "Refresh History"
   - See the new session appear!
   
   Display shows:
   ┌────────────┬──────────┬──────────────┬─────────┐
   │ Date       │ Time     │ Place        │ Name    │
   ├────────────┼──────────┼──────────────┼─────────┤
   │ 2025-11-08 │ 09:30:15 │ AI Lab - 301 │ John    │
   │ 2025-11-08 │ 09:30:15 │ AI Lab - 301 │ Jane    │
   └────────────┴──────────┴──────────────┴─────────┘
```

### Afternoon Lecture (2:00 PM)

```
1. HOME TAB:
   - Place: "Lecture Hall B"
   - Start Scanning
   - Finalize
   - Clear & Save Session

2. HISTORY TAB:
   - Click "Refresh History"
   - Now shows BOTH sessions:
   
   ┌────────────┬──────────┬──────────────┬─────────┐
   │ Date       │ Time     │ Place        │ Name    │
   ├────────────┼──────────┼──────────────┼─────────┤
   │ 2025-11-08 │ 09:30:15 │ AI Lab - 301 │ John    │
   │ 2025-11-08 │ 09:30:15 │ AI Lab - 301 │ Jane    │
   │ 2025-11-08 │ 14:15:42 │ Lecture Hall │ Alice   │
   │ 2025-11-08 │ 14:15:42 │ Lecture Hall │ Bob     │
   └────────────┴──────────┴──────────────┴─────────┘
```

### Filter to See Only Morning Session

```
HISTORY TAB - Filters:
- Place: "AI Lab"
- Click "Apply Filters"

Result: Shows only the morning session records
```

## Data Migration

### Old Format Support

If you have attendance data from the old version:
- Automatically migrated to new format on first load
- Appears as a session with:
  - Date: "Migrated"
  - Place: "Legacy Data"
  - All your old records preserved

## Troubleshooting

### "No history showing after saving session"

**Solution:**
1. Click "Refresh History" button
2. If still empty, check `data/attendance_sessions.json`
3. Make sure you clicked "Clear & Save Session" (not just Finalize)

### "Filters not working"

**Solution:**
1. Click "Clear Filters" first
2. Re-enter filter criteria
3. Click "Apply Filters"
4. Check date format (YYYY-MM-DD)

### "Old data disappeared"

**Solution:**
- Old data was migrated to a session called "Migrated - Legacy Data"
- Scroll through history to find it
- Or filter by Place: "Legacy"

## Export with Filters

### Export All Data
```
1. Clear all filters (or don't set any)
2. Click "Export to CSV" or "Export to JSON"
3. All sessions exported
```

### Export Filtered Data
```
Currently exports ALL data regardless of filters
Future enhancement: Export only filtered results
```

## Tips

1. **Always set Place**: Makes filtering much easier
2. **Use consistent naming**: "Lab 1" vs "LAB 1" - pick one style
3. **Refresh after saving**: Click refresh to see new sessions
4. **Date format matters**: Use YYYY-MM-DD (e.g., 2025-11-08)
5. **Partial place search**: Typing "Lab" finds "Lab 1", "Lab 2", etc.

## Keyboard Shortcuts

- Currently none implemented
- Future: Ctrl+F to focus on filters

## File Structure

```
data/
├── attendance_sessions.json     ← New format (sessions)
├── attendance_history.json      ← Old format (migrated once)
└── registered_devices.json      ← Student registrations
```

## Performance

- Filters are applied client-side (in memory)
- Very fast even with hundreds of records
- History reloaded from disk on refresh
- No database queries needed

## Run the App

```bash
cd /home/Sushruth/Project/Hackathonprj
source venv/bin/activate
python main.py
```

Now you have a powerful history management system with flexible filtering! 🎉
