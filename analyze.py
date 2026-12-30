from collections import Counter

failed_ips = []
failed_users = []

with open("auth.log") as file:
    for line in file:
        if "FAILED" in line:
            parts = line.split()
            user = parts[3].split("=")[1]
            ip = parts[4].split("=")[1]
            failed_users.append(user)
            failed_ips.append(ip)

print("Failed attempts:", len(failed_ips))
print("IPs:", Counter(failed_ips))
print("Targeted users:", Counter(failed_users))
