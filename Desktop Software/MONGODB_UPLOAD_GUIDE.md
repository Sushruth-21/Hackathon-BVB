# MongoDB Cloud Upload Feature

## Overview

The attendance tracker now includes **cloud backup** functionality using **MongoDB Atlas**. You can upload all your attendance history to a secure cloud database with a single click.

## Features

### 1. **Upload to MongoDB Button**
- Located in the **History Tab**
- Green button labeled "Upload to MongoDB"
- Uploads all attendance sessions to cloud database
- Confirmation dialog before upload

### 2. **MongoDB Stats in Admin Tab**
- Shows connection status
- Displays total sessions in cloud
- Shows latest upload timestamp
- Refresh button to update stats

### 3. **Automatic Metadata**
- Upload timestamp added to each session
- Source tracking ("Bluetooth Attendance Tracker")
- Preserves all session data

## How to Use

### Upload Attendance to Cloud

```
1. Go to History Tab
2. Click "Upload to MongoDB" (green button)
3. Confirm upload dialog
4. Wait for upload to complete
5. Success message shows number of sessions uploaded
```

### View Cloud Statistics

```
1. Go to Admin Tab
2. Scroll to "Cloud Database (MongoDB)" section
3. See:
   - Connection status
   - Total sessions in cloud
   - Latest upload time
4. Click "Refresh MongoDB Stats" to update
```

## MongoDB Configuration

The app connects to **MongoDB Atlas** cloud database:

```
Database: attendance_tracker
Collection: sessions
URL: mongodb+srv://cluster0.uajjoen.mongodb.net/
```

## Uploaded Data Format

### Each Session in MongoDB Contains:

```json
{
    "date": "2025-11-09",
    "time": "09:30:15",
    "place": "AI Lab - Room 301",
    "admin": "Prof. John Smith",
    "session_start": "2025-11-09T09:00:00.000000",
    "uploaded_at": "2025-11-09T06:37:15.396019",
    "upload_source": "Bluetooth Attendance Tracker",
    "records": [
        {
            "name": "John Doe",
            "usn": "2jh23AI001",
            "token": "23AI001",
            "timestamp": "2025-11-09T09:10:30.123456",
            "status": "Present"
        }
    ]
}
```

## Benefits

### For Users:
- ✅ **Cloud Backup**: Data safely stored in the cloud
- ✅ **Accessibility**: Access from anywhere with MongoDB Compass
- ✅ **Data Security**: MongoDB Atlas provides encryption
- ✅ **Scalability**: Can store unlimited sessions

### For Administrators:
- ✅ **Centralized Data**: All instructors' data in one place
- ✅ **Analytics**: Use MongoDB tools for advanced analytics
- ✅ **Reporting**: Query and generate reports easily
- ✅ **Data Integration**: Connect to other systems

## Use Cases

### 1. Daily Backup
```
End of each day:
1. Take attendance as normal
2. Click "Upload to MongoDB"
3. Cloud backup created ✓
```

### 2. Data Recovery
```
If local data is lost:
1. Access MongoDB Atlas
2. Download sessions
3. Restore to application
```

### 3. Centralized Reporting
```
Multiple instructors:
1. Each uploads their sessions
2. Admin accesses MongoDB
3. Generate consolidated reports
```

### 4. Long-term Storage
```
Keep historical data:
1. Upload all sessions
2. Clear local storage if needed
3. Data preserved in cloud
```

## MongoDB Atlas Dashboard

### Access Your Data:

1. **MongoDB Compass** (Desktop App):
   ```
   Connection String: mongodb+srv://haxi:haxi19204104@cluster0.uajjoen.mongodb.net/
   Database: attendance_tracker
   Collection: sessions
   ```

2. **MongoDB Atlas Web** (Browser):
   ```
   URL: https://cloud.mongodb.com/
   Login with your credentials
   Navigate to: Cluster0 → Database → attendance_tracker → sessions
   ```

### Query Examples:

**Find all sessions by an admin:**
```javascript
{ "admin": "Prof. John Smith" }
```

**Find sessions on a specific date:**
```javascript
{ "date": "2025-11-09" }
```

**Find sessions with absences:**
```javascript
{ "records.status": "Absent" }
```

**Count total students marked present:**
```javascript
db.sessions.aggregate([
  { $unwind: "$records" },
  { $match: { "records.status": "Present" } },
  { $count: "total_present" }
])
```

## Upload Process

### What Happens When You Click Upload:

1. **Confirmation**: Dialog asks for confirmation
2. **Connection**: Connects to MongoDB Atlas
3. **Preparation**: Adds metadata to each session
4. **Upload**: Sends all sessions to cloud
5. **Verification**: Confirms successful upload
6. **Notification**: Shows success message

### Upload Time:

- **Few sessions (1-10)**: < 2 seconds
- **Many sessions (10-100)**: 2-5 seconds
- **Large dataset (100+)**: 5-15 seconds

## Error Handling

### Common Errors:

**"Connection failed: No internet"**
- Check your internet connection
- Retry after connecting

**"Connection timeout"**
- Network is slow
- Wait and try again
- Check firewall settings

**"Authentication failed"**
- Database credentials issue
- Contact administrator

**"No sessions to upload"**
- You haven't saved any sessions yet
- Take attendance and save sessions first

## Data Privacy & Security

### Security Features:

1. **Encryption**: Data encrypted in transit (TLS/SSL)
2. **Authentication**: Password-protected database
3. **Access Control**: Only authorized users can access
4. **Audit Trail**: Upload timestamps tracked

### Privacy Considerations:

- ⚠️ Data is uploaded to a **cloud service**
- ⚠️ Ensure compliance with your institution's policies
- ⚠️ Student data should be handled responsibly
- ⚠️ Consider anonymizing data if required

## Multiple Uploads

### What Happens with Duplicate Uploads:

- Each upload creates **new documents**
- MongoDB doesn't automatically deduplicate
- You may have duplicate sessions if you upload multiple times
- Use the latest `uploaded_at` timestamp to identify most recent

### Best Practice:

- Upload **once per day** or **once per session**
- Keep track of what's been uploaded
- Use timestamps to identify duplicates

## Statistics Display

### Admin Tab Stats Show:

```
✓ Connected to MongoDB Atlas
Total Sessions in Cloud: 25
Latest Upload: 2025-11-09 06:37:15
```

### Refresh Stats:
- Click "Refresh MongoDB Stats" button
- Updates in real-time
- Shows current cloud database state

## Troubleshooting

### Upload Button Disabled

**Cause**: Upload in progress
**Solution**: Wait for current upload to complete

### "No history to upload"

**Cause**: No saved sessions
**Solution**: 
1. Take attendance
2. Click "Clear & Save Session"
3. Then try uploading

### Connection Issues

**Check**:
1. Internet connection active?
2. Firewall blocking MongoDB?
3. VPN interfering?
4. MongoDB Atlas service operational?

### Verify Upload

**Method 1**: Check stats in Admin tab
**Method 2**: Login to MongoDB Atlas web interface
**Method 3**: Use MongoDB Compass to browse data

## Advanced Usage

### Using MongoDB Compass:

1. **Install**: Download from mongodb.com/products/compass
2. **Connect**: Use connection string
3. **Browse**: View all uploaded sessions
4. **Export**: Download data as JSON/CSV
5. **Analyze**: Run queries and aggregations

### Integration with Other Tools:

- **Python**: Use `pymongo` to query data
- **Excel**: Export from Compass to CSV
- **Power BI**: Connect to MongoDB for dashboards
- **Tableau**: Visualize attendance data

## Files

- `mongodb_handler.py` - MongoDB connection and upload logic
- `requirements.txt` - Updated with `pymongo>=4.6.0`
- MongoDB config embedded in code (can be moved to .env file)

## Testing

```bash
# Test MongoDB connection
cd /home/Sushruth/Project/Hackathonprj
source venv/bin/activate
python mongodb_handler.py

# Should show:
# Connection successful!
# Total sessions in database: X
```

## Future Enhancements

Possible improvements:
- [ ] Download data from MongoDB to local
- [ ] Sync local and cloud data
- [ ] Delete specific sessions from cloud
- [ ] Export cloud data directly from app
- [ ] Real-time sync option
- [ ] Multiple database support

## Support

For MongoDB Atlas support:
- Documentation: https://docs.mongodb.com/
- Support: https://support.mongodb.com/

For app issues:
- Check connection with `python mongodb_handler.py`
- Review error messages
- Check MongoDB Atlas status page

Enjoy cloud backup for your attendance data! ☁️

## UPDATE: Student Data Upload

### What's Uploaded Now

When you click "Upload to MongoDB", the system uploads:

1. **All Attendance Sessions** (as before)
2. **All Registered Students** (NEW!)
   - Name
   - USN
   - Token
   - Device information
   - Registration timestamp

### MongoDB Collections

The data is stored in two collections:

#### Collection 1: `sessions`
Contains all attendance sessions with their records

#### Collection 2: `registered_students` (NEW)
Contains all registered students with their details

### Student Data Structure

```json
{
    "_id": "ObjectId(...)",
    "name": "John Doe",
    "usn": "2jh23AI001",
    "token": "23AI001",
    "device_name": "Device_23AI001",
    "device_id": "00:11:22:33:44:23:AI",
    "registration_time": "2025-11-09T10:30:00.123456",
    "uploaded_at": "2025-11-09T07:01:34.066356",
    "upload_source": "Bluetooth Attendance Tracker"
}
```

### Upload Confirmation Dialog

Now shows both counts:
```
This will upload:
• X session(s)
• Y registered student(s)

Do you want to continue?
```

### Stats Display

Admin tab now shows:
```
✓ Connected to MongoDB Atlas
Sessions in Cloud: 25
Students in Cloud: 150    ← NEW
Latest Upload: 2025-11-09 07:01
```

### Important Notes

- **Students are replaced** each time you upload (not appended)
- This ensures the cloud has the latest student list
- Old student data is removed before new upload
- Sessions are always appended (never deleted)

### Query Students in MongoDB

Using MongoDB Compass or shell:

**Find all students:**
```javascript
db.registered_students.find()
```

**Find student by USN:**
```javascript
db.registered_students.findOne({ "usn": "2jh23AI001" })
```

**Find by token:**
```javascript
db.registered_students.findOne({ "token": "23AI001" })
```

**Count total students:**
```javascript
db.registered_students.countDocuments()
```

**Find students registered after a date:**
```javascript
db.registered_students.find({
  "registration_time": { $gte: "2025-11-01T00:00:00" }
})
```

### Benefits of Student Upload

✅ **Backup**: Never lose your student registrations
✅ **Centralized**: All instructors share same student database
✅ **Sync**: Easy to sync students across multiple systems
✅ **Recovery**: Restore student list if local data lost
✅ **Analytics**: Query student registration patterns

### Example Workflow

```
Day 1:
1. Register 50 students locally
2. Upload to MongoDB
3. Result: 50 students in cloud ✓

Day 2:
1. Register 5 more students (total: 55 locally)
2. Upload to MongoDB
3. Result: 55 students in cloud ✓ (old 50 replaced + new 5)
```

Updated: 2025-11-09
