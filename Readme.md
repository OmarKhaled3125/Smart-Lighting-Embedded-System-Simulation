# Smart Lighting System Simulation

This project simulates a smart lighting system with a graphical user interface (GUI) using Python and Tkinter. It allows you to simulate light sensor readings, control a relay (light switch), and send real-time data to ThingSpeak for IoT dashboard visualization.

## Features

- Simulate light intensity using a slider.
- Automatic relay control based on light intensity.
- Manual relay override button.
- Real-time data display with timestamp.
- Sends data to ThingSpeak IoT platform.

## Requirements

- Python 3.x
- Required Python packages:
  - `tkinter` (usually included with Python)
  - `requests`
  - `pytz`

## Installation

1. Clone or download this repository.
2. Install the required Python packages:
   ```sh
   pip install requests pytz
   ```

## Usage

1. Run the GUI application:
   ```sh
   python smart_lighting_gui.py
   ```
2. Use the slider to adjust the simulated light intensity.
3. Observe the relay status indicator (ON/OFF).
4. Use the "Toggle Relay" button for manual override.
5. Real-time data is sent to ThingSpeak and displayed in the GUI.

## Files

- [`smart_lighting_gui.py`](smart_lighting_gui.py): Main Python GUI application.
- `Demo.mp4`: Demo video of the project.
- `Embedded Systems Project - Smart Lighting System Simulation Presentation.pdf` / `.pptx`: Project presentation files.

## Notes

- The ThingSpeak API key is hardcoded for demonstration. Replace it with your own key if needed.
- Internet connection is required to send data to ThingSpeak.

## License

This project is for educational
