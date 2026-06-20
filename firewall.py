def run_firewall():
    blocked_ports = [21, 23, 139, 445]
    incoming_scans = [22, 23, 80, 443, 445]
    
    print("--- SCANNING INCOMING TRAFFIC ---")
    for port in incoming_scans:
        if port in blocked_ports:
            print(f"ALERT: Intercepted malicious traffic on Port {port}!")
        else:
            print(f"Traffic allowed on Port {port}.")

# Run the automation tool
run_firewall()


