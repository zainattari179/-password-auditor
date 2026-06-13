# Password Strength Auditor

A cybersecurity tool that checks whether a password is weak by comparing it against the RockYou wordlist using SHA-256 hashing, simulating a real Rainbow Table attack.

## What It Does
- Takes a password as input from the user
- Converts it into a SHA-256 hash
- Loads 100,000 passwords from rockyou.txt into memory as a Rainbow Table
- Compares the user password hash against all stored hashes
- If a match is found, the password is WEAK and can be cracked
- If no match is found, the password is STRONG
- Also checks password length, uppercase letters, numbers, and special characters

## How To Run
- Install Python 3.x on your system
- Download rockyou.txt from: https://github.com/brannondorsey/naive-hashcat/releases/download/data/rockyou.txt
- Run this command in terminal: python password_auditor.py
- Enter the full path of rockyou.txt when asked

## How It Works
- 100,000 common passwords are loaded from rockyou.txt
- Each password is converted to SHA-256 hash and stored in a dictionary
- User input password is also converted to SHA-256 hash
- That hash is searched inside the dictionary
- If matched, password is crackable via Rainbow Table attack
- If not matched, password is considered strong

## Skills Used
- Python programming
- SHA-256 hashing using hashlib
- Rainbow Table attack simulation
- Password security analysis
- File handling and encoding

## Project By
Muhammad Talha Bilal 
