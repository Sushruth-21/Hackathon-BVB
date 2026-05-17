# MongoDB Upload Feature - Quick Setup

## What's New?

✅ **Upload to MongoDB** button in History tab (green)
✅ Cloud backup to MongoDB Atlas
✅ MongoDB stats in Admin tab
✅ Automatic metadata tracking

## Quick Start

### 1. Install Dependencies
```bash
pip install pymongo
# Already done in venv
```

### 2. Upload Data
```
1. History Tab → Click "Upload to MongoDB" (green button)
2. Confirm upload
3. Success! Data in cloud
```

### 3. View Stats
```
Admin Tab → See "Cloud Database (MongoDB)" section
Shows: Total sessions, Latest upload time
```

## MongoDB Connection

**Database**: MongoDB Atlas (Cloud)
**URL**: mongodb+srv://cluster0.uajjoen.mongodb.net/
**Database Name**: attendance_tracker
**Collection**: sessions

## Features

### Upload Button (History Tab)
- **Location**: Next to Export buttons
- **Color**: Green (#00A67E)
- **Function**: Uploads ALL attendance history to cloud
- **Confirmation**: Yes/No dialog before upload

### Stats Display (Admin Tab)
- **Connection Status**: ✓ Connected / ⚠️ Error
- **Total Sessions**: Count in cloud database
- **Latest Upload**: Timestamp of last upload
- **Refresh Button**: Update stats on demand

## Data Uploaded

Each session includes:
- Date, Time, Place, Admin
- All student records (Name, USN, Token, Status, Timestamp)
- **Added**: `uploaded_at` timestamp
- **Added**: `upload_source` identifier

## Test It

```bash
python main.py

# Steps:
1. Take some attendance (or have existing history)
2. History Tab → "Upload to MongoDB"
3. Wait for success message
4. Admin Tab → See stats update
5. Try "Refresh MongoDB Stats" button
```

## View Uploaded Data

### Option 1: MongoDB Compass (Desktop App)
```
1. Download from mongodb.com/products/compass
2. Connection string: mongodb+srv://haxi:haxi19204104@cluster0.uajjoen.mongodb.net/
3. Connect → attendance_tracker → sessions
4. View all uploaded sessions
```

### Option 2: MongoDB Atlas Web
```
1. Visit https://cloud.mongodb.com/
2. Login with credentials
3. Clusters → Cluster0 → Browse Collections
4. Database: attendance_tracker
5. Collection: sessions
```

## Troubleshooting

### "Connection failed"
- Check internet connection
- Verify MongoDB Atlas is accessible
- Check firewall settings

### "No history to upload"
- You need saved sessions first
- Take attendance → Save session → Then upload

### Upload stuck
- Wait (may take a few seconds for large datasets)
- Check internet speed
- Restart app if needed

## Security Note

⚠️ Data is uploaded to a **cloud database**
⚠️ Ensure compliance with your institution's data policies
⚠️ Connection is encrypted (TLS/SSL)
⚠️ Database is password-protected

## Benefits

✅ **Backup**: Never lose attendance data
✅ **Cloud Storage**: Access from anywhere
✅ **Scalable**: Store unlimited sessions
✅ **Secure**: Encrypted connections
✅ **Centralized**: All instructors' data in one place

## Example Workflow

```
Daily Routine:
1. Morning: Set admin name
2. Take attendance in Lab 1
3. Save session
4. Afternoon: Take attendance in Hall B
5. Save session
6. End of day: Upload to MongoDB
7. Done! Data backed up to cloud
```

## Files Added/Modified

- ✅ `mongodb_handler.py` - MongoDB connection logic
- ✅ `requirements.txt` - Added pymongo
- ✅ `main.py` - Added upload button and stats
- ✅ `MONGODB_UPLOAD_GUIDE.md` - Full documentation
- ✅ `MONGODB_SETUP.md` - This quick guide

## Run the App

```bash
cd /home/Sushruth/Project/Hackathonprj
source venv/bin/activate
python main.py
```

Enjoy cloud backup! ☁️
