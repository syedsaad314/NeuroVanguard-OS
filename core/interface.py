from colorama import Fore, Style, init
import os

init(autoreset=True)

class Theme:
    BG = Fore.BLACK + Style.BRIGHT
    TEXT = Fore.WHITE + Style.BRIGHT
    ACCENT = Fore.YELLOW + Style.BRIGHT
    SUCCESS = Fore.GREEN + Style.BRIGHT
    WARNING = Fore.MAGENTA + Style.BRIGHT
    CRITICAL = Fore.RED + Style.BRIGHT

    @staticmethod
    def header():
        os.system('cls' if os.name == 'nt' else 'clear')
        print(f"{Theme.BG}=" * 74)
        print(f"{Theme.BG}‖ {Theme.TEXT}NV-VANGUARD OS {Theme.BG}| {Theme.ACCENT}SESSION: ACTIVE {Theme.BG}| {Theme.TEXT}VER: 4.0.0-PRO{Theme.BG} ‖")
        print(f"{Theme.BG}=" * 74)

    @staticmethod
    def render_bar(label, value, suffix=""):
        color = Theme.SUCCESS if value < 40 else Theme.ACCENT if value < 80 else Theme.CRITICAL
        width = 40
        filled = int((max(0, min(value, 100)) / 100) * width)
        bar = f"{color}{'⣿' * filled}{Theme.BG}{'⡀' * (width - filled)}"
        print(f"{Theme.BG}❯ {Theme.TEXT}{label:<12} {Theme.BG}[{bar}{Theme.BG}] {color}{value:>5.1f}{suffix}")