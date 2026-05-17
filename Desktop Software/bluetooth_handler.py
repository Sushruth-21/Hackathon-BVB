
import asyncio
from bleak import BleakScanner
from bleak.exc import BleakError

# Service UUID used by the Android app
SERVICE_UUID = "0000180d-0000-1000-8000-00805f9b34fb"

# Check if Bluetooth is available
BLUETOOTH_AVAILABLE = True

async def check_bluetooth_available():
    """Check if Bluetooth hardware/service is available."""
    global BLUETOOTH_AVAILABLE
    try:
        devices = await BleakScanner.discover(timeout=0.5)
        BLUETOOTH_AVAILABLE = True
        return True
    except (BleakError, Exception) as e:
        print(f"Bluetooth not available: {e}")
        print("Falling back to simulation mode...")
        BLUETOOTH_AVAILABLE = False
        return False

async def scan_for_devices_ble(registered_devices, stop_event, scan_duration=10):
    """
    Scans for BLE devices and returns a list of tokens of registered devices found.
    Matches the Android app's BLE advertising format using Service Data.
    """
    print("Starting BLE scan...")
    found_devices = []
    
    try:
        devices = await BleakScanner.discover(timeout=scan_duration, return_adv=True)
        
        for device_address, (device, advertisement_data) in devices.items():
            if stop_event.is_set():
                print("Stop event detected, stopping scan...")
                break
                
            print(f"Found device: {device.address} - {device.name}")
            
            # The Android app advertises with Service Data under SERVICE_UUID
            # Format: "Name:StudentID" (e.g., "John Doe:2jh23AI001")
            if advertisement_data.service_data:
                for uuid_key, data in advertisement_data.service_data.items():
                    # Check if this is our service UUID
                    if str(uuid_key).lower() == SERVICE_UUID:
                        try:
                            payload = data.decode('utf-8')
                            print(f"Decoded service data: {payload}")
                            
                            # Parse the payload: "Name:StudentID"
                            if ':' in payload:
                                parts = payload.split(':', 1)
                                if len(parts) == 2:
                                    name, student_id = parts
                                    # Extract last 7 characters as token
                                    if len(student_id) >= 7:
                                        token = student_id[-7:]
                                        print(f"Extracted token: {token} from student ID: {student_id}")
                                        
                                        if token in registered_devices:
                                            if token not in found_devices:
                                                print(f"Found registered device with token: {token} (Name: {name})")
                                                found_devices.append(token)
                                        else:
                                            print(f"Token {token} not registered in system")
                        except UnicodeDecodeError as e:
                            print(f"Could not decode service data for {device.address}: {e}")
                        except Exception as e:
                            print(f"Error parsing service data: {e}")
                            
    except Exception as e:
        print(f"Error during BLE scan: {e}")

    print(f"Scan finished. Found {len(found_devices)} registered devices.")
    return found_devices

def run_ble_scan(registered_devices, stop_event, scan_duration=10):
    """
    Wrapper to run the async BLE scan in a synchronous context.
    Falls back to simulation mode if Bluetooth is not available.
    """
    try:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        # Check if Bluetooth is available
        is_available = loop.run_until_complete(check_bluetooth_available())
        
        if is_available:
            return loop.run_until_complete(scan_for_devices_ble(registered_devices, stop_event, scan_duration))
        else:
            # Fall back to simulation
            from bluetooth_simulator import simulate_ble_scan
            return loop.run_until_complete(simulate_ble_scan(registered_devices, stop_event, scan_duration))
    finally:
        loop.close()

if __name__ == '__main__':
    # Example usage:
    import threading
    test_registered_devices = {
        "23AI001": {"name": "Test Student", "usn": "2jh23AI001"},
        # Add more devices here for testing
    }
    
    stop_event = threading.Event()
    
    # To test this, you would need the Android BLE advertiser app
    # that broadcasts service data with Service UUID 0000180D-0000-1000-8000-00805F9B34FB
    # Format: "Name:StudentID" (e.g., "John Doe:2jh23AI001")
    found_tokens = run_ble_scan(test_registered_devices, stop_event, 10)
    print("Found tokens:", found_tokens)
