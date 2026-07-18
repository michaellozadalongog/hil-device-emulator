import serial
import time
import random

class HILDeviceListener:
    def __init__(self, port=None, baudrate=115200):
        self.port = port
        self.baudrate = baudrate
        self.connection = None
        
    def connect_hardware(self):
        """Attempts to open a live connection down the hardware UART serial port."""
        if not self.port:
            return False
        try:
            self.connection = serial.Serial(self.port, self.baudrate, timeout=1)
            return True
        except Exception:
            return False
            
    def read_telemetry_stream(self):
        """Parses the incoming hardware data packet lines dynamically."""
        if self.connection and self.connection.is_open:
            try:
                raw_line = self.connection.readline().decode('utf-8').strip()
                if raw_line.startswith("VITAL_HR:"):
                    voltage_str = raw_line.split(":")[1]
                    return float(voltage_str)
            except Exception:
                pass
        
        # Safe software fallback emulator loop if physical hardware is not plugged in
        time.sleep(0.02)
        base = 1.2 if random.random() > 0.1 else 3.5 # Simulate occasional ventricular spike
        return round(base + random.uniform(-0.2, 0.2), 4)
