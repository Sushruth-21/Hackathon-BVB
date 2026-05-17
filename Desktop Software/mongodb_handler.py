"""
MongoDB integration for uploading attendance history to cloud database.
"""

from pymongo import MongoClient
from datetime import datetime
import json

# MongoDB Configuration
MONGODB_URL = "mongodb+srv://haxi:haxi19204104@cluster0.uajjoen.mongodb.net/?appName=Cluster0"
DATABASE_NAME = "attendance_tracker"
COLLECTION_NAME = "sessions"

def connect_mongodb():
    """Connect to MongoDB and return the collection."""
    try:
        client = MongoClient(MONGODB_URL, serverSelectionTimeoutMS=5000)
        # Test the connection
        client.server_info()
        db = client[DATABASE_NAME]
        collection = db[COLLECTION_NAME]
        return collection, None
    except Exception as e:
        return None, str(e)

def upload_sessions_to_mongodb(sessions, registered_devices=None, current_place=None):
    """Upload all attendance sessions and registered students to MongoDB."""
    if not sessions:
        return False, "No sessions to upload"
    
    try:
        collection, error = connect_mongodb()
        if error:
            return False, f"Connection failed: {error}"
        
        # Get database
        db = collection.database
        
        # Add upload timestamp to each session
        upload_time = datetime.now().isoformat()
        sessions_with_metadata = []
        
        for session in sessions:
            session_copy = session.copy()
            session_copy['uploaded_at'] = upload_time
            session_copy['upload_source'] = 'Bluetooth Attendance Tracker'
            sessions_with_metadata.append(session_copy)
        
        # Insert all sessions
        result = collection.insert_many(sessions_with_metadata)
        uploaded_count = len(result.inserted_ids)
        
        # Upload registered students if provided
        students_uploaded = 0
        if registered_devices:
            students_collection = db['registered_students']
            students_data = []
            
            for token, device in registered_devices.items():
                student_doc = {
                    'name': device.get('name'),
                    'usn': device.get('usn'),
                    'token': token,
                    'device_name': device.get('device_name'),
                    'device_id': device.get('device_id'),
                    'registration_time': device.get('registration_time'),
                    'current_place': current_place if current_place else 'Not specified',
                    'uploaded_at': upload_time,
                    'upload_source': 'Bluetooth Attendance Tracker'
                }
                students_data.append(student_doc)
            
            if students_data:
                # Clear existing students and upload fresh data
                students_collection.delete_many({})
                students_result = students_collection.insert_many(students_data)
                students_uploaded = len(students_result.inserted_ids)
        
        message = f"Successfully uploaded {uploaded_count} sessions"
        if students_uploaded > 0:
            message += f" and {students_uploaded} registered students"
        
        return True, message
    
    except Exception as e:
        return False, f"Upload failed: {str(e)}"

def get_mongodb_stats():
    """Get statistics from MongoDB collection."""
    try:
        collection, error = connect_mongodb()
        if error:
            return None, error
        
        db = collection.database
        
        # Get sessions stats
        total_sessions = collection.count_documents({})
        
        # Get latest upload time
        latest = collection.find_one(sort=[("uploaded_at", -1)])
        latest_upload = latest.get('uploaded_at', 'Never') if latest else 'Never'
        
        # Get students stats
        students_collection = db['registered_students']
        total_students = students_collection.count_documents({})
        
        stats = {
            'total_sessions': total_sessions,
            'total_students': total_students,
            'latest_upload': latest_upload,
            'connection_status': 'Connected'
        }
        
        return stats, None
    
    except Exception as e:
        return None, str(e)

def clear_mongodb_collection():
    """Clear all data from MongoDB collection (use with caution!)"""
    try:
        collection, error = connect_mongodb()
        if error:
            return False, error
        
        result = collection.delete_many({})
        return True, f"Deleted {result.deleted_count} documents"
    
    except Exception as e:
        return False, str(e)

if __name__ == '__main__':
    # Test connection
    print("Testing MongoDB connection...")
    collection, error = connect_mongodb()
    if error:
        print(f"Connection failed: {error}")
    else:
        print("Connection successful!")
        stats, err = get_mongodb_stats()
        if stats:
            print(f"Total sessions in database: {stats['total_sessions']}")
            print(f"Latest upload: {stats['latest_upload']}")
