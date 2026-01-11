import shutil


# 1. Get Disk Usage Statistics
# We pass "/" to check the main root drive
total, used, free = shutil.disk_usage("/")

# 2. Math Time (Convert bytes to Gigabytes)
# 1 GB = 1024^3 bytes
free_gb = free // (2**30)
total_gb = total // (2**30)


print(f"Free space: {free_gb} GB")
print(f"Total space: {total_gb} GB")


# 3. The "Logic" (This is where Python beats Bash)
disk_percent_used = (used / total) * 100

print(f"Disk usage: {disk_percent_used:.2f}%")

if disk_percent_used > 75:
    print("Warning: Disk usage is above 75%! Consider cleaning up some space.")
else:
    print("Disk usage is within acceptable limits.")