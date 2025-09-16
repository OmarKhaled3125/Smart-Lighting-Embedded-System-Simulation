import tkinter as tk
from tkinter import ttk
from datetime import datetime
import pytz
import requests

#------------------------------------------------------------------------

class SmartLightingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Lighting System")
        self.light_intensity = 0
        self.relay_state = False

        # Relay Indicator
        self.relay_status_label = ttk.Label(root, text='Relay Status: OFF')
        self.relay_status_label.pack(pady=10)

        # Light Sensor Simulation
        self.light_slider = ttk.Scale(root, from_=0, to=100, orient='horizontal', command=self.update_light_intensity)
        self.light_slider.pack(pady=20)

        self.light_label = ttk.Label(root, text='Light Intensity: 0')
        self.light_label.pack(pady=10)

        self.update_relay_status()  # Initial update

        # Manual Override Button
        self.override_button = ttk.Button(root, text='Toggle Relay', command=self.toggle_relay)
        self.override_button.pack(pady=20)

        # IoT Dashboard Simulation
        self.data_label = ttk.Label(root, text='Real-time Data:')
        self.data_label.pack(pady=10)

        self.real_time_data = ttk.Label(root, text='Time: ' + datetime.now(pytz.timezone('Etc/GMT+2')).isoformat())
        self.real_time_data.pack(pady=10)

#------------------------------------------------------------------------

    def update_light_intensity(self, value):
        self.light_intensity = int(float(value))
        self.light_label.config(text=f'Light Intensity: {self.light_intensity}')
        self.update_relay_status()  # Update relay status based on light intensity
        self.send_data_to_thingspeak()  # Send data to ThingSpeak

    def update_relay_status(self):
        if self.light_intensity < 50:
            self.relay_state = True
            self.relay_status_label.config(text='Relay Status: ON', background='green')
        else:
            self.relay_state = False
            self.relay_status_label.config(text='Relay Status: OFF', background='red')
        self.send_data_to_thingspeak()  # Send data to ThingSpeak

    def toggle_relay(self):
        self.relay_state = not self.relay_state
        self.update_relay_status()  # Update relay status display
        self.send_data_to_thingspeak()  # Send data to ThingSpeak

    def send_data_to_thingspeak(self):
        url = f'https://api.thingspeak.com/update?api_key=TA0D3213TSW9LIH9&field1={self.light_intensity}&field2={1 if self.relay_state else 0}'
        response = requests.get(url)
        if response.status_code == 200:
            print('Data sent successfully')
        else:
            print('Failed to send data')

#------------------------------------------------------------------------

if __name__ == '__main__':
    root = tk.Tk()
    app = SmartLightingSystem(root)
    root.mainloop()