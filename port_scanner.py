# Our second Proof of Work: A basic target port simulator
import time

target_host = "192.168.1.1"

# A list of common ports we want to scan
ports_to_scan = [22, 80, 443, 8080]

print(f"Starting scan on host: {target_host}\n")
time.sleep(1) # This pauses the script for 1 second to feel real

# The Loop: 'port' becomes a temporary variable that holds each number one by one
for port in ports_to_scan:
    print(f"Checking Port {port}...")
    time.sleep(0.5)
    
    # We will simulate finding one open port for now
    if port == 443:
        print(f"[!] SUCCESS: Port {port} is OPEN (HTTPS Service found!)")
    else:
        print(f"[-] Port {port} is closed.")
    print("-" * 20)

print("\nScan complete. No other vulnerabilities detected.")

