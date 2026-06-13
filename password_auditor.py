import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode('utf-8')).hexdigest()


def build_rainbow_table(wordlist_path, limit=100000):
    print(f"\n[*] Building Rainbow Table from first {limit} passwords...")
    print("[*] Please wait...\n")
    
    rainbow_table = {}
    count = 0
    
    try:
        with open(wordlist_path, 'r', encoding='latin-1') as f:
            for line in f:
                if count >= limit:
                    break
                password = line.strip()
                if password:
                    hashed = hash_password(password)
                    rainbow_table[hashed] = password
                    count += 1
        
        print(f"[+] Rainbow Table ready with {count} passwords!")
        return rainbow_table
    
    except FileNotFoundError:
        print(f"[!] ERROR: File '{wordlist_path}' not found!")
        return None


def check_password(password, rainbow_table):
    user_hash = hash_password(password)
    
    print(f"\n--- Password Analysis ---")
    print(f"[*] Your Password : {password}")
    print(f"[*] SHA-256 Hash  : {user_hash}")
    
    if user_hash in rainbow_table:
        print(f"\n[!!!] ALERT: THIS PASSWORD IS WEAK!")
        print(f"[!!!] Found in rockyou.txt: '{rainbow_table[user_hash]}'")
        print(f"[!!!] Anyone can crack this using a Rainbow Table attack!")
    else:
        print(f"\n[+] GOOD: This password was NOT found in the common list.")
        print(f"[+] Looks STRONG against the tested wordlist.")
    
    print(f"\n--- Extra Strength Checks ---")
    
    if len(password) < 8:
        print("[!] WARNING: Password is less than 8 characters — very weak!")
    else:
        print(f"[+] Length: {len(password)} characters — OK")
    
    if any(c.isupper() for c in password):
        print("[+] Capital letters: Found")
    else:
        print("[!] Capital letters: Missing — please add!")
    
    if any(c.isdigit() for c in password):
        print("[+] Numbers: Found")
    else:
        print("[!] Numbers: Missing — please add!")
    
    if any(c in "!@#$%^&*()_+-=[]{}|;':\",./<>?" for c in password):
        print("[+] Special characters: Found")
    else:
        print("[!] Special characters: Missing — please add!")


def main():
    print("=" * 55)
    print("   PASSWORD STRENGTH AUDITOR — Rainbow Table Demo")
    print("=" * 55)
    
    wordlist_path = input("\n[?] Enter full path of rockyou.txt: ").strip()
    wordlist_path = wordlist_path.strip('"').strip("'")
    
    rainbow_table = build_rainbow_table(wordlist_path, limit=100000)
    
    if rainbow_table is None:
        print("\n[!] Exiting — file not found.")
        return
    
    while True:
        print("\n" + "-" * 55)
        password = input("[?] Enter password to check (or type 'exit'): ").strip()
        
        if password.lower() == 'exit':
            print("\n[*] Goodbye!")
            break
        
        if not password:
            print("[!] Please enter something!")
            continue
        
        check_password(password, rainbow_table)


if __name__ == "__main__":
    main()