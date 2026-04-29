import sys
import subprocess
import time
from pathlib import Path

def main():
    if len(sys.argv) < 3:
        print("Usage: mpru <name> <state>")
        return
    
    target = f"{sys.argv[1]} {sys.argv[2]}"
    timestamp = int(time.time())
    log_file = Path(f"/data/data/com.termux/files/home/MPRU/logs/{sys.argv[1]}_{timestamp}.txt")
    
    print(f"Scraping OSINT for: {target}")
    # Using curl to fetch DDG results
    cmd = f"curl -s 'https://html.duckduckgo.com/html/?q={target.replace(' ', '+')}'"
    result = subprocess.check_output(cmd, shell=True).decode('utf-8')
    
    with open(log_file, "w") as f:
        f.write(f"Search for: {target}\n{result}")
    print(f"Findings logged to {log_file}")

if __name__ == "__main__":
    main()
