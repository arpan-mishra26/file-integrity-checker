import hashlib

def calculate_sha256(file_path):
    sha256_hash = hashlib.sha256()

    try:
        with open(file_path, "rb") as file:
            while True:
                chunk=file.read(4096)
                if not chunk:
                    break
                sha256_hash.update(chunk)

        return sha256_hash.hexdigest()

    except FileNotFoundError:
        print(f"[ERROR] file not found: {file_path}")

    except PermissionError:
        print(f"[ERROR] permission denied: {file_path}")


if __name__ == "__main__":
    test_file = "test_files/sample.txt"
    result = calculate_sha256(test_file)
    print(f"File: {test_file}")
    print(f"SHA-256: {result}")


    