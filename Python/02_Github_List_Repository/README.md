# List Public GitHub Repositories 🔍

**What this project does**

Simple script that queries the GitHub public API and prints information about repositories for a given user. The included example fetches repositories for the `kubernetes` user and prints the first repo's name and star count.

**Files**

- `api_test.py` — uses `requests` to call the GitHub API and print results.

## Requirements 🔧

- Python 3.6+
- `requests` library

## Setup & Install 🛠️

1. Create and activate a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install requests
```

## Usage 💡

Run the script directly:

```bash
python api_test.py
```

The script will print whether it successfully connected and will display the first repository's name and star count.

**Tips / Notes**

- The script uses the public API which is rate-limited. If you plan to make many requests, consider authenticating with a personal access token and passing it in headers.

> Example header when using a token:
> ```py
> headers = {"Authorization": f"token {os.environ['GITHUB_TOKEN']}"}
> ```

---

*Author: Amaobi Obikobe*