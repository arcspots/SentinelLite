from datetime import datetime

def log_event(proc_info, risk_level, reasons):
    with open("logs.txt", "a") as f:
        f.write(f"\n[{datetime.now()}]\n")
        f.write(f"Name: {proc_info['name']}\n")
        f.write(f"PID: {proc_info['pid']}\n")
        f.write(f"Path: {proc_info['path']}\n")
        f.write(f"Memory: {proc_info['memory_mb']} MB\n")
        f.write(f"Risk: {risk_level}\n")
        f.write("Reasons:\n")
        for r in reasons:
            f.write(f" - {r}\n")
        f.write("-" * 40 + "\n")