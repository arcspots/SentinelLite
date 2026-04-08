from config import SUSPICIOUS_NAMES, SUSPICIOUS_PATH_KEYWORDS, MEMORY_THRESHOLD_MB

def analyze_process(proc_info):
    score = 0
    reasons = []

    name = proc_info["name"].lower()
    path = proc_info["path"]
    memory = proc_info["memory_mb"]

    for keyword in SUSPICIOUS_NAMES:
        if keyword in name:
            score += 40
            reasons.append("Suspicious name pattern")

    for keyword in SUSPICIOUS_PATH_KEYWORDS:
        if keyword in path:
            score += 50
            reasons.append("Executed from suspicious directory")

    if memory > MEMORY_THRESHOLD_MB:
        score += 30
        reasons.append("High memory usage")

    return score, reasons