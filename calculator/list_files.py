import os

cwd = os.getcwd()
for root, dirs, files in os.walk(cwd):
    print(f"Dir: {root}")
    for f in files:
        path = os.path.join(root, f)
        size = os.path.getsize(path)
        print(f"  {f} ({size} bytes)")