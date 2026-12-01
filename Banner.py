
#!/usr/bin/env python3

import os
import sys

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
WHITE = "\033[97m"
RESET = "\033[0m"

def clear():
    os.system("clear" if os.name != "nt" else "cls")

def banner():

    clear()

    print(GREEN + r"""
     █████╗ ████████╗███╗   ███╗
    ██╔══██╗╚══██╔══╝████╗ ████║
    ███████║   ██║   ██╔████╔██║
    ██╔══██║   ██║   ██║╚██╔╝██║
    ██║  ██║   ██║   ██║ ╚═╝ ██║
    ╚═╝  ╚═╝   ╚═╝   ╚═╝     ╚═╝
    """ + RESET)

    print(CYAN + "       ATM-XFS SECURITY TOOLKIT" + RESET)
    print(WHITE + "       Version: 1.0.0" + RESET)
    print(WHITE + "       Author: Drick kamande" + RESET)

    print(GREEN + "\n[+] Security Research Mode" + RESET)
    print(GREEN + "[+] Offline Mode" + RESET)
    print(GREEN + "[+] Defensive Assessment Mode" + RESET)

    print(RED + "\n----------------------------------------")
    print("      UNAUTHORIZED  USE ONLY")
    print("----------------------------------------" + RESET)

if __name__ == "__main__":
    banner()
