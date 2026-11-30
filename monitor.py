import os
import json 
from hash_utils import calculate_sha256

def create_baseline(target_dir, baseline_file="baseline.json"):
    baseline = {}

    for root,dirs,files in os.walk(target_dir):
        for filename in files:
            file_path = os.path.join(root,filename)
            file_hash = calculate_sha256(file_path)


            if file_hash:
                baseline[file_path] = file_hash

    with open(baseline_file, "w", encoding="utf-8") as f:
        json.dump(baseline, f, indent=4)

    print(f"[+] Baseline created with {len(baseline)} files saved to {baseline_file}")



def verify_integrity(target_dir,baseline_file="baseline.json"):
    if not os.path.exists(baseline_file):
        print(f"[ERROR] Baseline file not found: {baseline_file}")
        return

    with open(baseline_file, "r", encoding="utf-8") as f:
        baseline = json.load(f)

    print("[*] Verifying file integrity...")

    for root, dirs, files in os.walk(target_dir):
        for filename in files:
            file_path = os.path.join(root, filename)
            current_hash = calculate_sha256(file_path)

            if file_path in baseline:
                if current_hash == baseline[file_path]:
                    print(f"[OK] Unchanged: {file_path}")
                else:
                    print(f"[ALERT] Modified: {file_path}")


if __name__ == "__main__":
    verify_integrity("test_files")