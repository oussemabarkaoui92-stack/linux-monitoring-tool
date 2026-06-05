import psutil

print("===== SYSTEM MONITOR =====")

cpu = psutil.cpu_percent(interval=1)
print(f"CPU Usage : {cpu}%")

ram = psutil.virtual_memory().percent
print(f"RAM Usage : {ram}%")

disk = psutil.disk_usage('/').percent
print(f"Disk Usage : {disk}%")

print("\n===== DETAILS =====")

print(f"CPU Cores : {psutil.cpu_count()}")
print(f"Total RAM : {round(psutil.virtual_memory().total / (1024**3),2)} GB")

if cpu < 80 and ram < 80:
    print("\nSystem Status : OK")
else:
    print("\nSystem Status : WARNING")