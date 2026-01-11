# Monitor Disk Usage ✅

**What this project does**

This small script reports disk usage (total and free space in GB) and the percentage of disk used. It prints a warning when usage exceeds 75%.

**Files**

- `monitor.py` — main script that checks disk usage using Python's `shutil` module.

## Requirements 🔧

- Python 3.6+

## Setup & Install 🛠️

1. Create and activate a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
```

2. No extra packages are needed for this script (it uses the standard library).

## Usage 💡

Run the script directly:

```bash
python monitor.py
```

You will see output like:

```
Free space: 120 GB
Total space: 256 GB
Disk usage: 53.12%
Disk usage is within acceptable limits.
```

**Note:** If you want a configurable threshold, modify `monitor.py` and change the `75` in `if disk_percent_used > 75:` to your desired percentage or extend the script to accept a command-line argument.

---

*Author: Amaobi Obikobe*