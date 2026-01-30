# AI-SRE System Resource Logger

## Overview
This lightweight Python tool monitors CPU and memory usage of the system over time, logs the data for analysis, and alerts when thresholds are exceeded. It helps track system health in real-time for proactive maintenance.

## Architecture
- Python script using psutil library
- Periodic system resource monitoring
- Logging with timestamps
- Threshold-based alerting

## Flow
graph TD
A[Start Monitoring] --> B[Fetch CPU & Memory Usage]
B --> C[Log Data]
C --> D{Threshold Exceeded?}
D -- Yes --> E[Log Warning]
D -- No --> F[Wait Interval]
F --> B

## Usage
1. Install dependencies:
   `pip install psutil`

2. Run the script:
   `python monitor.py --interval 5 --cpu-threshold 80 --mem-threshold 70`

3. Monitor logs in `system_monitor.log`

## References
- [psutil Documentation](https://psutil.readthedocs.io/)
- [Python Logging](https://docs.python.org/3/library/logging.html)

