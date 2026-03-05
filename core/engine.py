import psutil
import time
from datetime import datetime

class SystemEngine:
    def __init__(self):
        self.prev_io = psutil.net_io_counters()
        self.prev_time = time.time()
        self.log_file = f"session_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

    def log_event(self, event):
        with open(self.log_file, "a") as f:
            f.write(f"[{datetime.now().strftime('%H:%M:%S')}] {event}\n")

    def get_stats(self):
        now = time.time()
        curr_io = psutil.net_io_counters()
        dt = now - self.prev_time if now > self.prev_time else 0.1
        tx = (curr_io.bytes_sent - self.prev_io.bytes_sent) / 1024 / dt
        rx = (curr_io.bytes_recv - self.prev_io.bytes_recv) / 1024 / dt
        self.prev_io = curr_io
        self.prev_time = now
        return {
            "cpu": psutil.cpu_percent(), "ram": psutil.virtual_memory().percent,
            "tx_raw": tx, "rx_raw": rx,
            "tx_vis": min((tx * 5), 100) if tx < 20 else min(tx, 100),
            "rx_vis": min((rx * 5), 100) if rx < 20 else min(rx, 100)
        }