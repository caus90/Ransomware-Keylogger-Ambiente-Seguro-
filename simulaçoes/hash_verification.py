import hashlib, os

for file in os.listdir("dados"):
    with open(f"dados/{file}", "rb") as f:
        h = hashlib.sha256(f.read()).hexdigest()
        print(file, "→", h)
