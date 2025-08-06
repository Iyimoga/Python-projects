# block_test.py

host_path = r"C:\Windows\System32\drivers\etc\hosts"
entry = "127.0.0.1 testblock.com\n"

try:
    with open(host_path, 'r+') as file:
        content = file.read()
        if entry not in content:
            file.write(entry)
            print("✅ Entry added to hosts.")
        else:
            print("ℹ️ Entry already exists.")
except Exception as e:
    print(f"❌ Failed to write to hosts file: {e}")
