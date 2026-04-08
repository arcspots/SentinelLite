import psutil #type: ignore 

def get_processes():
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'exe', 'memory_info']):
        try:
            processes.append({
                "pid": proc.info['pid'],
                "name": proc.info['name'] or "Unknown",
                "path": proc.info['exe'] or "Unknown",
                "memory_mb": round(proc.info['memory_info'].rss / 1024 / 1024, 2)
            })
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return processes