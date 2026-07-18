import time
import random
from pathlib import Path

def run_mock_stealer():
    decoy_dir = Path.cwd() / "decoys"
    
    if not decoy_dir.exists() or not decoy_dir.is_dir():
        print(f"[-] Decoy directory not found at {decoy_dir}. Start the server first.")
        return

    print("[*] Initiating simulated info-stealer sequence...")
    
    for filepath in decoy_dir.iterdir():
        if filepath.is_file():
            print(f"[*] Accessing {filepath.name}...")
            
            # Append a space to trigger the on_modified event
            try:
                with open(filepath, 'a') as f:
                    f.write(" ")
                print(f"[+] Successfully extracted {filepath.name}")
            except Exception as e:
                print(f"[-] Failed to access {filepath.name}: {e}")
            
            # Wait 1-3 seconds for realistic dashboard UI effect
            time.sleep(random.uniform(1.0, 3.0))
            
    print("[*] Sequence complete. Check your server logs.")

if __name__ == "__main__":
    run_mock_stealer()