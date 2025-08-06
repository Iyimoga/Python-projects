import time
from datetime import datetime as dt

# Path to the real hosts file
host_path = r"C:\Users\HomePC\Desktop\python_project\site_blocker.py"

# IP to redirect blocked websites to
redirect = "127.0.0.1"

# List of sites to block
websites = [
    "www.facebook.com", "facebook.com",
    "www.twitter.com", "twitter.com",
    "www.instagram.com", "instagram.com"
]

# Define working hours
start_hour = 8
end_hour = 18

while True:
    now = dt.now()
    if dt(now.year, now.month, now.day, start_hour) < now < dt(now.year, now.month, now.day, end_hour):
        print("🧠 Focus time — Blocking websites...")
        with open(host_path, 'r+') as file:
            content = file.read()
            for website in websites:
                entry = redirect + " " + website + "\n"
                if entry not in content:
                    file.write(entry)
    else:
        print("✅ Break time — Unblocking websites...")
        with open(host_path, 'r+') as file:
            lines = file.readlines()
            file.seek(0)
            for line in lines:
                if not any(website in line for website in websites):
                    file.write(line)
            file.truncate()
    time.sleep(5)
