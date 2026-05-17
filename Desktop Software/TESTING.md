# Testing Guide - Bluetooth Attendance Tracker

## Quick Test in Simulation Mode

Since your system doesn't have Bluetooth hardware, the app automatically runs in **simulation mode**.

### Step-by-Step Test:

1. **Start the Application**
   ```bash
   cd /home/Sushruth/Project/Hackathonprj
   source venv/bin/activate
   python main.py
   ```

2. **Register Test Students**
   
   In the GUI, go to the "Device Registration" section and register these students:
   
   | Name         | USN          | Place   |
   |--------------|--------------|---------|
   | John Doe     | 2jh23AI001   | Lab 1   |
   | Jane Smith   | 2jh23AI002   | Lab 1   |
   | Bob Johnson  | 2jh23CS015   | Lab 2   |
   | Alice Brown  | 2jh23EC025   | Lab 3   |

3. **Test Scanning**
   - Click **"Start Scanning"** button
   - Watch the console output (terminal) to see simulated devices being discovered
   - The simulator will randomly discover the registered devices
   - When a match is found, attendance is automatically marked
   - Click **"Stop Scanning"** to stop

4. **Test Manual Attendance**
   - In the "Manual Attendance" section
   - Enter USN or token (e.g., "2jh23AI001" or "23AI001")
   - Click **"Mark Manually"**
   - Student should be marked present

5. **View History**
   - Go to the **"History"** tab
   - See all attendance records
   - Click **"Export to CSV"** or **"Export to JSON"**

6. **Test Delete Profile**
   - In the "Delete Profile" section
   - Enter a USN (e.g., "2jh23AI001")
   - Click **"Delete Profile"**
   - Confirm deletion

## Simulated Devices

The simulator has 4 pre-configured "devices":

```python
John Doe      - USN: 2jh23AI001 - Token: 23AI001
Jane Smith    - USN: 2jh23AI002 - Token: 23AI002
Bob Johnson   - USN: 2jh23CS015 - Token: 23CS015
Alice Brown   - USN: 2jh23EC025 - Token: 23EC025
```

## Testing with Real Bluetooth

If you have access to a system with Bluetooth:

### Prerequisites:
1. Computer with Bluetooth adapter
2. Android phone with the BLE advertiser app installed
3. Linux system with BlueZ (or Windows/Mac with proper drivers)

### Steps:

1. **Enable Bluetooth** on your computer
   ```bash
   # Linux
   sudo systemctl start bluetooth
   bluetoothctl power on
   ```

2. **Register a Student** in the GUI
   - Name: Your name
   - USN: Must match what's in the Android app
   - Place: Your location

3. **Start Android App**
   - Open the BLE advertiser app
   - Ensure Name and Student ID match what you registered
   - Click "Start Advertising"
   - Button should turn red and say "Stop Advertising"

4. **Scan in GUI**
   - Click "Start Scanning" in the Python app
   - The app will detect the Bluetooth advertisement
   - Attendance will be marked automatically

5. **Verify**
   - Check the attendance table on the Home tab
   - Check the History tab
   - Export the data

## Console Output Examples

### Simulation Mode:
```
Bluetooth not available: No Bluetooth adapters found.
Falling back to simulation mode...
Starting SIMULATED BLE scan...
[Simulated] Found device advertising:
  Payload: John Doe:2jh23AI001
  Token: 23AI001
  ✓ Registered device found: John Doe
```

### Real Bluetooth Mode:
```
Starting BLE scan...
Found device: XX:XX:XX:XX:XX:XX - Pixel 6
Decoded service data: John Doe:2jh23AI001
Extracted token: 23AI001 from student ID: 2jh23AI001
Found registered device with token: 23AI001 (Name: John Doe)
Scan finished. Found 1 registered devices.
```

## Troubleshooting

### Simulation shows "Not registered"
- Make sure you registered the student with the exact USN
- Token must match the last 7 characters of USN
- Example: USN "2jh23AI001" → Token "23AI001"

### Can't see attendance records
- Click "Refresh History" button
- Check if attendance was actually marked (duplicate prevention may block it)
- Look in `data/attendance_history.json`

### App crashes when scanning
- Check console output for errors
- Ensure virtual environment is activated
- Try reinstalling dependencies: `pip install -r requirements.txt`

## Data Files

All data is stored in the `data/` directory:

```
data/
├── registered_devices.json    # Student registrations
├── attendance_history.json    # All attendance records
└── scan_history.csv          # CSV export of history
```

You can manually inspect these files to verify data is being saved correctly.
