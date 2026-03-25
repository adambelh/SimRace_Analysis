# GT7 Telemetry Analysis System

Real-time analysis of Gran Turismo 7 lap data: detect corners, braking zones, and compare lap performance.

## What It Does

- 🔐 **Receives** live telemetry from PS5 via UDP (60 Hz)
- 🔓 **Decrypts** packets using Salsa20 cipher
- 📊 **Analyzes** laps to detect corners and braking zones
- ⚖️ **Compares** two laps to show performance differences
- 📈 **Visualizes** results with matplotlib

## Quick Start

### Prerequisites
- Python 3.8+
- *(Optional)* Gran Turismo 7 on PS5 for live recording

### Installation
```bash
cd Project_GT7
pip install -r requirements.txt
```

### ⚡ Test Immediately with Sample Data
You can test the full analysis and comparison features **without a PS5** using the included CSV files from recorded lap data:

**Windows:**
```bash
run_demo.bat
```

**Mac/Linux:**
```bash
bash run_demo.sh
```

Or manually:
```bash
cd Project_GT7
python corner/main.py csvLogs/gt7_23-06-11-50.csv csvLogs/gt7_24-06-16-40.csv
```

## Example Output

```
[BRAKING] Braking Point Comparison:
Braking 1: DDistance = 2.08 m [OK]
Braking 2: DDistance = 9.55 m [OK]
Braking 3: DDistance = 19.3 m [FAIL]
Braking 4: DDistance = 1.79 m [OK]
Braking 5: DDistance = 0.84 m [OK]
Braking 6: DDistance = 4.12 m [OK]
Braking 7: DDistance = 13.08 m [FAIL]

[CORNERS] Corner Speed Comparison:
Corner 1: DSpeed = -20.54 km/h | DDist = 10.64 m [FAIL]
Corner 2: DSpeed = -4.9 km/h | DDist = 6.79 m [OK]
Corner 3: DSpeed = 6.5 km/h | DDist = 27.8 m [OK]
Corner 4: DSpeed = -4.0 km/h | DDist = 9.27 m [OK]
Corner 5: DSpeed = -19.47 km/h | DDist = 55.09 m [FAIL]
Corner 6: DSpeed = -17.21 km/h | DDist = 20.75 m [FAIL]
Corner 7: DSpeed = -21.36 km/h | DDist = 27.77 m [FAIL]
```

### Visualization

![Lap Comparison Visualization](images/Comparision_lap_RedBull_Ring.png)

The matplotlib output shows both laps overlaid on a track map with corners marked and braking zones highlighted.

## Live Recording & Analysis (PS5 Required)

To record live telemetry from your PS5 and analyze it:

1. **Record a lap:**
```bash
cd Project_GT7
python telemetry/main.py
```

2. **Analyze and compare your recorded laps:**
```bash
cd corner
python main.py ../csvLogs/lap1.csv ../csvLogs/lap2.csv
```

## Project Structure

```
Project_GT7/
├── telemetry/       # Recording from PS5 (UDP, decryption)
│   ├── decrypt.py   # Salsa20 cipher
│   ├── network.py   # UDP socket
│   └── main.py      # Start recording
│
├── corner/          # Analysis & visualization
│   ├── lap_analyzer.py      # Detect corners/braking
│   ├── lap_comparator.py    # Compare laps
│   └── main.py              # Run analysis
│
├── csvLogs/         # Sample CSV data
└── dataLog/         # Data logging (CSV/SQLite)
```

## How It Works

1. **UDP Reception** - Listens on port 33740 for PS5 telemetry (60 Hz, 296 bytes/packet)
2. **Decryption** - Salsa20 cipher with IV extraction and XOR-based nonce derivation
3. **Analysis** - Detects corners (min speed points) and braking zones (brake input > 0%)
4. **Comparison** - Spatial matching of corners/braking by position, speed delta calculation
5. **Visualization** - Matplotlib shows track layout with both laps overlaid

## Technologies

**Language:** Python 3.8+  
**Libraries:** PyCryptodome (Salsa20), Matplotlib  
**Protocol:** UDP/IP, 60 Hz real-time streaming

## References

- **GT7 UDP Protocol:** [MacManley/gt7-udp](https://github.com/MacManley/gt7-udp) - Original UDP telemetry reverse engineering and Salsa20 encryption documentation
