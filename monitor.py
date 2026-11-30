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


if __name__ == "__main__":
    create_baseline("test_files")