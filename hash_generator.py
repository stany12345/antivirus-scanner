import hashlib

files = ["samples/safe.txt", "samples/malware.txt"]

for file in files:
    sha256 = hashlib.sha256()

    with open(file, "rb") as f:
        sha256.update(f.read())

    print(file, sha256.hexdigest())
