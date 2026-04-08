import time
from process_monitor import get_processes
from detection_engine import analyze_process
from risk_scoring import calculate_risk
from logger_engine import log_event
from config import SCAN_INTERVAL

seen_pids = set()

def main():
    print("=" * 50)
    print("SentinelLite v0.1 - Monitoring Started")
    print("=" * 50)

    while True:
        processes = get_processes()

        for proc in processes:
            if proc["pid"] not in seen_pids:
                seen_pids.add(proc["pid"])

                score, reasons = analyze_process(proc)
                risk = calculate_risk(score)

                print("\n[+] New Process Detected")
                print(f"Name: {proc['name']}")
                print(f"PID: {proc['pid']}")
                print(f"Path: {proc['path']}")
                print(f"Memory: {proc['memory_mb']} MB")
                print(f"Risk Level: {risk}")
                print(f"Risk Score: {score}")
                print(f"Reasons: {reasons}")
                print("-" * 50)

                if risk != "LOW":
                    log_event(proc, risk, reasons)

        time.sleep(SCAN_INTERVAL)

if __name__ == "__main__":
    main()