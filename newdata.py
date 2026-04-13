#!/usr/bin/env python3
import sys, datetime, os, re

LOG_FILE = os.path.expanduser("~/newdata_vault.txt")
BOLD, GREEN, CYAN, YELLOW, RESET = "\033[1m", "\033[32m", "\033[36m", "\033[33m", "\033[0m"

def is_code(text):
    patterns = [r'def\s+', r'function\s+', r'import\s+', r'const\s+', r'\{', r'\}', r';$', r'^\s*npm', r'^\s*git']
    return any(re.search(p, text, re.MULTILINE) for p in patterns)

def view_data():
    if not os.path.exists(LOG_FILE):
        print("Vault is empty.")
        return
    with open(LOG_FILE, "r") as f:
        for line in f:
            if line.startswith("="): print(f"{YELLOW}{line.strip()}{RESET}")
            elif line.startswith("DATE:"): print(f"{CYAN}{line.strip()}{RESET}")
            elif line.startswith("TYPE: CODE"): print(f"{GREEN}{line.strip()}{RESET}")
            elif line.startswith("TYPE: TEXT"): print(f"{CYAN}{line.strip()}{RESET}")
            elif line.startswith("---"): print(f"{YELLOW}{line.strip()}{RESET}")
            else: print(line, end="")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--view":
        view_data()
    else:
        print(f"{BOLD}{CYAN}--- NewData Collector ---{RESET}\nPaste & press Ctrl+D to save.\n" + "-"*30)
        try:
            content = sys.stdin.read().strip()
        except EOFError:
            sys.exit()
        if not content:
            sys.exit()
        
        type_label = "CODE" if is_code(content) else "TEXT"
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"\n{'='*50}\nDATE: {timestamp}\nTYPE: {type_label}\n{'-'*50}\n{content}\n"
        
        with open(LOG_FILE, "a") as f:
            f.write(entry)
        print(f"{BOLD}Saved to: {LOG_FILE}{RESET}")
