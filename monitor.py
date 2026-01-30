import argparse
import psutil
import time
import logging

logging.basicConfig(filename='system_monitor.log',
                    level=logging.INFO,
                    format='%(asctime)s %(levelname)s:%(message)s')

def monitor(interval, cpu_thresh, mem_thresh):
    while True:
        cpu = psutil.cpu_percent(interval=1)
        memory = psutil.virtual_memory().percent

        logging.info(f"CPU Usage: {cpu}%, Memory Usage: {memory}%")

        if cpu > cpu_thresh:
            logging.warning(f"High CPU usage detected: {cpu}%")
        if memory > mem_thresh:
            logging.warning(f"High Memory usage detected: {memory}%")

        time.sleep(interval)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description="System Resource Logger")
    parser.add_argument('--interval', type=int, default=5, help='Seconds between checks')
    parser.add_argument('--cpu-threshold', type=int, default=80, help='CPU usage alert threshold')
    parser.add_argument('--mem-threshold', type=int, default=70, help='Memory usage alert threshold')

    args = parser.parse_args()
    monitor(args.interval, args.cpu_threshold, args.mem_threshold)
