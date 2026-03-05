import math, time, sys
from core.interface import Theme

def phase_shift_wave(duration=4):
    start = time.time()
    while time.time() - start < duration:
        t = time.time() * 15
        offset = int((math.sin(t * 0.4) + math.cos(t * 0.2) + 2) * 12)
        wave = f"{Theme.BG}░" * offset + f"{Theme.ACCENT}⚡" + f"{Theme.BG}░" * (50 - offset)
        sys.stdout.write(f"\r {Theme.BG}〈 {wave} {Theme.BG}〉")
        sys.stdout.flush()
        time.sleep(0.04)
    print("\n")