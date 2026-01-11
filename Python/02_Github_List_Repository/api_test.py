import requests


try:


    # 1. The Target
    # We are hitting the public GitHub API (no password needed for public data)
    url = "https://api.github.com/users/kubernetes/repos"


    # 2. Make the Request
    # This is like running "curl" but inside Python
    response = requests.get(url)


    # 3. Check the Status
    # Remember Week 1? We want a 200 OK.

    if response.status_code == 200:
        print("✅ Successfully connected to GitHub!")

        data = response.json()

        first_repo = data[0]

        print(f"The first repo name is {first_repo['name']}")
        print(f"stars: {first_repo['stargazers_count']}")

        # for repo in data:
        #     print(f" repo name is {repo['name']}")
        #     print(f"stars: {repo['stargazers_count']}")

        
            
    else:
        print(f"❌ Error: {response.status_code}")
except requests.exceptions.ConnectionError:
    # 2. The Safety Net
    print("❌ ERROR: Could not connect to the server. Check your internet or the URL.")
except Exception as e:
    # 3. The Catch-All (for other weird errors)
    print(f"❌ An unexpected error occurred: {e}")