# F1 Lap Telemetry Visualizer
Visualizes real Formula 1 telemetry data using the FastF1 Python library.

## What it does
Plots speed, throttle, brake input, and DRS activation across a lap distance
for any driver in any session — pulled directly from official F1 timing data.

## Output
![Verstappen Bahrain 2024 Qualifying](ver_bahrain_q.png)

## Tech used
- Python
- FastF1
- Matplotlib
- Pandas

## What I learned
Telemetry is the process of learning and analysing a car's driving style
While analysing, I noticed an anomaly between 973m - 1000m where the DRS plot jumps to 14 and then back at 12. This means that at 973m, the rear wing flap was completely open and then the sensors logged it at the 1000m as just open.