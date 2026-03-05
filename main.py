from core.interface import Theme as ui
from core.engine import SystemEngine
from modules.security import Security
from modules.visuals import phase_shift_wave
import psutil, time

def main():
    engine = SystemEngine()
    engine.log_event("KERNEL_BOOT_SEQUENCE_COMPLETE")
    
    while True:
        ui.header()
        data = engine.get_stats()
        
        ui.render_bar("PROCESSOR", data['cpu'], "%")
        ui.render_bar("MEMORY", data['ram'], "%")
        ui.render_bar("NET_UP", data['tx_vis'], f" Kb/s")
        ui.render_bar("NET_DOWN", data['rx_vis'], f" Kb/s")
        
        print(f"\n{ui.BG}┌── {ui.TEXT}TOP PROCESS ANALYSIS " + "─" * 46)
        try:
            for p in sorted(psutil.process_iter(['name', 'cpu_percent']), key=lambda x: x.info['cpu_percent'], reverse=True)[:3]:
                if "Idle" in p.info['name']: continue
                print(f"{ui.BG}│ {ui.ACCENT}0x{p.pid:<5} {ui.TEXT}{p.info['name'][:15]:<15} {ui.get_dynamic_color(p.info['cpu_percent'] * 5)}{p.info['cpu_percent']:>5.1f}% IMPACT")
        except: pass
        print(f"{ui.BG}└──" + "─" * 71)
        
        print(f"\n{ui.TEXT}[1] {ui.ACCENT}WAVE {ui.TEXT}[2] {ui.ACCENT}SCAN {ui.TEXT}[3] {ui.ACCENT}LOG_EVENT {ui.TEXT}[0] {ui.ACCENT}EXIT")
        cmd = input(f"\n{ui.BG}NV_ROOT@VANGUARD:~$ {ui.TEXT}").strip()

        if cmd == '1': phase_shift_wave()
        elif cmd == '2':
            leaks = Security.run_audit()
            engine.log_event(f"SECURITY_SCAN_RESULT: {leaks if leaks else 'HARDENED'}")
            print(f"{ui.SUCCESS if not leaks else ui.CRITICAL}Result: {leaks if leaks else 'CLEAN'}"); time.sleep(2)
        elif cmd == '3':
            msg = input(f"{ui.ACCENT}Enter Log Entry: ")
            engine.log_event(f"USER_NOTE: {msg}")
        elif cmd == '0':
            engine.log_event("SYSTEM_SHUTDOWN_INITIATED")
            print(f"{ui.CRITICAL}De-initializing Kernel..."); break

if __name__ == "__main__":
    main()