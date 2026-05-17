"""
Bluetooth Simulator for testing without actual BLE hardware.
Simulates Android devices advertising their presence.
"""

import asyncio
import random
from datetime import datetime

class SimulatedDevice:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id
        self.token = student_id[-7:] if len(student_id) >= 7 else student_id
        
    def get_payload(self):
        return f"{self.name}:{self.student_id}"

# Simulated devices that might be "advertising"
SIMULATED_DEVICES = [
    SimulatedDevice("John Doe", "2jh23AI001"),
    SimulatedDevice("Jane Smith", "2jh23AI002"),
    SimulatedDevice("Bob Johnson", "2jh23CS015"),
    SimulatedDevice("Alice Brown", "2jh23EC025"),
]

async def simulate_ble_scan(registered_devices, stop_event, scan_duration=10):
    """
    Simulates BLE scanning by randomly 'discovering' simulated devices.
    """
    print("Starting SIMULATED BLE scan...")
    print("=" * 60)
    print("NOTE: This is a simulation. No actual Bluetooth scanning.")
    print("=" * 60)
    
    found_devices = []
    
    try:
        # Simulate scanning over the duration
        for i in range(scan_duration):
            if stop_event.is_set():
                print("Stop event detected, stopping scan...")
                break
            
            # Randomly "discover" 0-2 devices per second
            num_discovered = random.randint(0, 2)
            devices_to_discover = random.sample(SIMULATED_DEVICES, min(num_discovered, len(SIMULATED_DEVICES)))
            
            for sim_device in devices_to_discover:
                print(f"[Simulated] Found device advertising:")
                print(f"  Payload: {sim_device.get_payload()}")
                print(f"  Token: {sim_device.token}")
                
                if sim_device.token in registered_devices:
                    if sim_device.token not in found_devices:
                        print(f"  ✓ Registered device found: {sim_device.name}")
                        found_devices.append(sim_device.token)
                    else:
                        print(f"  - Already recorded: {sim_device.name}")
                else:
                    print(f"  ✗ Not registered in system")
                print()
            
            await asyncio.sleep(1)
            
    except Exception as e:
        print(f"Error during simulated scan: {e}")
    
    print(f"Simulated scan finished. Found {len(found_devices)} registered devices.")
    return found_devices

def run_simulated_scan(registered_devices, stop_event, scan_duration=10):
    """
    Wrapper to run the simulated scan.
    """
    try:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        return loop.run_until_complete(simulate_ble_scan(registered_devices, stop_event, scan_duration))
    finally:
        loop.close()

if __name__ == '__main__':
    import threading
    
    test_registered = {
        "23AI001": {"name": "John Doe", "usn": "2jh23AI001"},
        "23AI002": {"name": "Jane Smith", "usn": "2jh23AI002"},
    }
    
    stop_event = threading.Event()
    found = run_simulated_scan(test_registered, stop_event, 5)
    print(f"\nFinal result: {found}")
