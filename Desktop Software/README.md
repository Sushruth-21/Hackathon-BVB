# Hackathon Project - Bluetooth Attendance Tracker

A desktop GUI application for tracking attendance using Bluetooth Low Energy (BLE) devices with an Android companion app.

## Features

- ✅ Device Registration with student details (Name, USN, Place)
- ✅ BLE Scanning for automated attendance
- ✅ Manual Attendance marking
- ✅ Delete Profile functionality
- ✅ Attendance History with CSV/JSON export
- ✅ Light/Dark mode interface
- ✅ Scrollable UI for better usability
- ✅ **Simulation mode** for testing without Bluetooth hardware

## Installation

### Prerequisites
- Python 3.8+
- Bluetooth adapter (for real BLE scanning) OR run in simulation mode

### Install Dependencies

```bash
pip install -r requirements.txt
```

Or manually:
```bash
pip install customtkinter bleak
```

## Usage

### Run the Application

```bash
python3 main.py
```

### Bluetooth Modes

**1. Real Bluetooth Mode** (if Bluetooth hardware is available):
- The app will automatically detect and use your Bluetooth adapter
- Scans for actual BLE advertisements from Android devices

**2. Simulation Mode** (automatic fallback):
- Activates when no Bluetooth hardware is detected
- Simulates BLE device discovery for testing
- Randomly "discovers" simulated devices during scanning

## How It Works

### Android App Integration

The Android app (`AdvertiserActivity.java`) broadcasts BLE advertisements with:
- **Service UUID:** `0000180D-0000-1000-8000-00805F9B34FB`
- **Service Data Format:** `"Name:StudentID"` (e.g., "John Doe:2jh23AI001")
- **Token:** Last 7 characters of the Student ID (e.g., "23AI001")

### Workflow

1. **Register Students**: Enter name, USN (e.g., 2jh23AI001), and location
2. **Android Device**: Student opens the Android app and starts advertising
3. **Scan for Attendance**: Click "Start Scanning" in the Python GUI
4. **Automatic Detection**: App detects BLE advertisements and marks attendance
5. **View History**: Check attendance records and export to CSV/JSON

### Manual Operations

- **Manual Attendance**: Enter USN or token to mark attendance manually
- **Delete Profile**: Remove a registered student by USN/token
- **Export Data**: Save attendance history as CSV or JSON

## Testing in Simulation Mode

When Bluetooth hardware is not available, the app uses simulation mode:

1. Register test students (e.g., USN: "2jh23AI001")
2. Click "Start Scanning"
3. The simulator will randomly "discover" devices
4. Matching tokens will be marked present

**Simulated Devices:**
- John Doe: 2jh23AI001 (token: 23AI001)
- Jane Smith: 2jh23AI002 (token: 23AI002)
- Bob Johnson: 2jh23CS015 (token: 23CS015)
- Alice Brown: 2jh23EC025 (token: 23EC025)

## Project Structure

```
Hackathonprj/
├── main.py                  # GUI application
├── database.py              # Data storage/retrieval
├── bluetooth_handler.py     # BLE scanning logic
├── bluetooth_simulator.py   # Simulation mode
├── AdvertiserActivity.java  # Android BLE advertiser
├── requirements.txt         # Python dependencies
├── data/                    # Data storage directory
│   ├── registered_devices.json
│   ├── attendance_history.json
│   └── scan_history.csv
└── venv/                    # Virtual environment
```

## Troubleshooting

### "Bluetooth not available" message
- **Virtual Machine**: Bluetooth may not be accessible in VMs
- **WSL**: Windows Subsystem for Linux doesn't support Bluetooth
- **Solution**: Use simulation mode (automatic) or run on native Linux/Windows

### No devices detected in real mode
1. Ensure Bluetooth is enabled on your computer
2. Check Android app is advertising (button should say "Stop Advertising")
3. Ensure student is registered with correct USN
4. Verify Android device is within range (~10 meters)

### Permission errors (Linux)
```bash
sudo usermod -a -G bluetooth $USER
# Log out and log back in
```

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/your-feature-name`)
3. Make your changes
4. Commit your changes (`git commit -m 'Add some feature'`)
5. Push to the branch (`git push origin feature/your-feature-name`)
6. Open a Pull Request

## License

This project is licensed under the MIT License.

## Future Enhancements

- [ ] Database integration (MySQL/PostgreSQL)
- [ ] Multi-admin support with authentication
- [ ] Real-time attendance dashboard
- [ ] Email/SMS notifications
- [ ] QR code backup for attendance
- [ ] Web interface

