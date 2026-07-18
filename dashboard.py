import tkinter as tk
from tkinter import messagebox
import threading
from app import HILDeviceListener

class HILDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("Hardware-in-the-Loop Diagnostic Suite")
        self.root.geometry("500x320")
        self.root.configure(bg="#1a1c23")
        
        self.listener = HILDeviceListener()
        self.running = False
        
        # Header GUI Design
        header = tk.Label(root, text="💻 Physical Microcontroller HIL Emulator", font=("Helvetica", 13, "bold"), fg="#a6e3a1", bg="#1a1c23")
        header.pack(pady=15)
        
        # Connection Controls
        conn_frame = tk.Frame(root, bg="#1a1c23")
        conn_frame.pack(pady=5)
        
        tk.Label(conn_frame, text="COM/Serial Port:", font=("Helvetica", 10), fg="white", bg="#1a1c23").grid(row=0, column=0, padx=5)
        self.txt_port = tk.Entry(conn_frame, width=15, font=("Helvetica", 10), bg="#282a36", fg="white", insertbackground="white")
        self.txt_port.insert(0, "/dev/cu.usbserial")
        self.txt_port.grid(row=0, column=1, padx=5)
        
        self.btn_toggle = tk.Button(root, text="Start Hardware Telemetry", font=("Helvetica", 11, "bold"), bg="#89b4fa", fg="black", width=25, height=2, command=self.toggle_stream)
        self.btn_toggle.pack(pady=20)
        
        # Live Numerical Monitor View
        monitor_frame = tk.Frame(root, bg="#111216", bd=2, relief=tk.SOLID)
        monitor_frame.pack(fill=tk.X, padx=30, pady=10)
        
        self.lbl_vitals = tk.Label(monitor_frame, text="SIGNAL: 0.0000 V", font=("Courier", 24, "bold"), fg="#ffb86c", bg="#111216")
        self.lbl_vitals.pack(pady=15)

    def toggle_stream(self):
        if not self.running:
            self.running = True
            self.listener.port = self.txt_port.get()
            self.listener.connect_hardware()
            
            self.btn_toggle.config(text="Stop Streaming Pipeline", bg="#f38ba8")
            threading.Thread(target=self.update_stream_data, daemon=True).start()
        else:
            self.running = False
            self.btn_toggle.config(text="Start Hardware Telemetry", bg="#89b4fa")

    def update_stream_data(self):
        while self.running:
            voltage = self.listener.read_telemetry_stream()
            self.lbl_vitals.config(text=f"SIGNAL: {voltage:+.4f} V")

if __name__ == "__main__":
    root = tk.Tk()
    app = HILDashboard(root)
    root.mainloop()
