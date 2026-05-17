# Bluetooth Attendance Tracker

This project is a desktop GUI application for tracking attendance using Bluetooth Low Energy (BLE) devices.

## Features

*   **GUI:** A user-friendly interface built with `customtkinter`, featuring both light and dark modes.
*   **Device Registration:** Register devices with student details.
*   **Attendance Scanning:** Scan for registered BLE devices to take attendance.
*   **Manual Attendance:** Manually mark attendance by entering USN/token.
*   **Delete Profile:** Remove registered student profiles.
*   **History & Logging:** View attendance history and export it to CSV or JSON.
*   **Admin Controls:** Select an admin for the session.
*   **Data Storage:** All data is stored locally in the `data` directory.
*   **Scrollable Interface:** All tabs support scrolling for better usability.

## How to Run the Application

1.  **Install dependencies:**
    ```bash
    pip install customtkinter bleak
    ```

2.  **Run the main application:**
    ```bash
    python3 main.py
    ```

## How it Works

The application uses the `bleak` library to scan for BLE devices. It looks for devices advertising with a specific Service UUID and Service Data format.

### Android App Advertising Format
The Android app (AdvertiserActivity.java) broadcasts BLE advertisements with:
- **Service UUID:** `0000180D-0000-1000-8000-00805F9B34FB`
- **Service Data Format:** `"Name:StudentID"` (e.g., "John Doe:2jh23AI001")
- The token is extracted as the **last 7 characters** of the Student ID

### Registration & Scanning
When a device is registered, the application stores the student's information in `data/registered_devices.json`. The token (last 7 characters of USN) is used as the unique identifier.

When scanning, the Python app:
1. Detects BLE advertisements with the correct Service UUID
2. Decodes the Service Data to extract the Student ID
3. Extracts the last 7 characters as the token
4. Matches the token against registered devices
5. Marks attendance if a match is found

When attendance is taken, the records are stored in `data/attendance_history.json` and `data/scan_history.csv`.

## Project Structure

*   `main.py`: The main entry point and GUI application.
*   `database.py`: Handles all data storage and retrieval.
*   `bluetooth_handler.py`: Manages all Bluetooth scanning and discovery.
*   `AdvertiserActivity.java`: Android app code for BLE advertising.
*   `data/`: Directory for storing application data.
    *   `registered_devices.json`: Stores information about registered devices.
    *   `attendance_history.json`: Stores the history of all attendance scans.
    *   `scan_history.csv`: CSV export of the attendance history.