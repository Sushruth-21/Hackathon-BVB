# New Features Added - Attendance Tracker

## ✅ Features Implemented

### 1. **Token Display in GUI**
- **Token column** now shows the extracted 7-character token for each student
- Visible in the attendance table on the Home tab
- Format: Last 7 characters of USN (e.g., "2jh23AI001" → "23AI001")

### 2. **Cutoff Time for Late Marking**
- **Set Cutoff Time**: Enter time in HH:MM format (e.g., "09:30")
- Students scanned **before cutoff** → Marked as **"Present"** (green background)
- Students scanned **after cutoff** → Marked as **"Late"** (yellow background)
- Cutoff status displayed in the UI

### 3. **Finalize Attendance - Mark Absent**
- Click **"Finalize Attendance"** button
- All registered students who were **NOT scanned** are marked as **"Absent"** (red background)
- Confirmation dialog before finalizing
- Summary shows how many students marked absent

### 4. **Color-Coded Status**
- 🟢 **Present**: Green background (#ccffcc)
- 🟡 **Late**: Yellow background (#ffffcc)
- 🔴 **Absent**: Red/Pink background (#ffcccc)

### 5. **Session Tracking**
- Tracks which students were scanned in current session
- Prevents duplicate marking on the same day
- Status persists in attendance history

## How to Use

### Step 1: Set Cutoff Time (Optional)
```
1. Enter time in "Cutoff Time" field (e.g., "09:30")
2. Click "Set Cutoff"
3. Status will show "Cutoff: 09:30" in green
```

### Step 2: Start Scanning
```
1. Click "Start Scanning"
2. Students detected will appear in the table
3. Token is displayed in the "Token" column
4. Status shows "Present" or "Late" based on cutoff time
5. Background color indicates status
```

### Step 3: Finalize Attendance
```
1. After scanning period ends
2. Click "Finalize Attendance"
3. Confirm the action
4. All non-scanned students marked as "Absent"
5. Summary shows absent count
```

## Example Workflow

### Scenario: Class at 9:00 AM, Late after 9:15 AM

```
09:00 AM - Set cutoff time to "09:15"
09:05 AM - Start Scanning
09:10 AM - John Doe scanned → Status: Present (green)
09:20 AM - Jane Smith scanned → Status: Late (yellow)
09:30 AM - Stop Scanning
09:35 AM - Finalize Attendance
         - Bob Johnson not scanned → Status: Absent (red)
         - Alice Brown not scanned → Status: Absent (red)
```

## Visual Status Guide

| Status | Background Color | When Applied |
|--------|-----------------|--------------|
| Present | 🟢 Green | Scanned before cutoff time |
| Late | 🟡 Yellow | Scanned after cutoff time |
| Absent | 🔴 Red/Pink | Not scanned, marked by "Finalize" |

## Testing Example

### 1. Register Students
```
Name: John Doe, USN: 2jh23AI001, Place: Lab 1
Name: Jane Smith, USN: 2jh23AI002, Place: Lab 1
Name: Bob Johnson, USN: 2jh23CS015, Place: Lab 2
Name: Alice Brown, USN: 2jh23EC025, Place: Lab 3
```

### 2. Set Cutoff Time
```
Enter: 12:15
Click: Set Cutoff
```

### 3. Start Scanning
```
Click: Start Scanning
- Simulator will randomly discover devices
- John Doe detected → Token: 23AI001 → Status depends on time
- Jane Smith detected → Token: 23AI002 → Status depends on time
```

### 4. Finalize
```
Click: Finalize Attendance
- Bob Johnson → Marked Absent (not scanned)
- Alice Brown → Marked Absent (not scanned)
```

## Manual Attendance

Manual attendance also respects cutoff time:
- Enter USN or token
- Click "Mark Manually"
- If before cutoff → "Present (Manual)"
- If after cutoff → "Late (Manual)"

## Data Storage

All status information is saved to:
- `data/attendance_history.json` - Full records with status
- `data/scan_history.csv` - CSV export

Each record includes:
```json
{
  "name": "John Doe",
  "usn": "2jh23AI001",
  "timestamp": "2025-11-08T12:10:30.123456",
  "status": "Present"  // or "Late" or "Absent"
}
```

## Tips

1. **Set cutoff time first** before scanning
2. **Don't finalize** until scanning period is complete
3. **Export data** after finalizing for records
4. **Check History tab** to see all attendance records
5. **Token is always displayed** for verification

## Features Summary

✅ Token displayed in attendance table  
✅ Cutoff time setting  
✅ Present/Late status based on time  
✅ Finalize button to mark absent  
✅ Color-coded backgrounds  
✅ Session tracking  
✅ Duplicate prevention  
✅ Manual attendance with time awareness  

## Run the Application

```bash
cd /home/Sushruth/Project/Hackathonprj
source venv/bin/activate
python main.py
```

Enjoy your enhanced attendance tracking system! 🎉
