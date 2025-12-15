class Color:
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    CYAN = "\033[96m"
    RESET = "\033[0m"


def success(msg):
    print(f"{Color.GREEN}[+] {msg}{Color.RESET}")

def warning(msg):
    print(f"{Color.YELLOW}[!] {msg}{Color.RESET}")

def info(msg):
    print(f"{Color.CYAN}[*] {msg}{Color.RESET}")

def error(msg):
    print(f"{Color.RED}[X] {msg}{Color.RESET}")