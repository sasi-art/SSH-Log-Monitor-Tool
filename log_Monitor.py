log_file = "server_logs.txt"

try:
    with open(log_file, "r") as f:
        lines = f.readlines()
        for line in lines:
            if "Failed password" in line:
                print("\n[!!!] SECURITY ALERT [!!!]")
                attacker_ip = line.split()[-1]
                print(f"hacker detected from ip: {attacker_ip}")
                print("action: block this ip in cisco router immediately!")
except FileNotFoundError:
    print("error: server_logs.txt file not found")