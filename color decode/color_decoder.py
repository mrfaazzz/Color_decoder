import sys
import time
import os

# --- ANSI COLOR CODES ---
CYBER_GREEN = '\033[38;2;0;255;100m'
CYBER_CYAN = '\033[38;2;0;255;255m'
ALERT_RED = '\033[38;2;255;50;50m'
CHANNEL_R = '\033[38;2;255;85;85m'
CHANNEL_G = '\033[38;2;85;255;85m'
CHANNEL_B = '\033[38;2;85;170;255m'
DIM = '\033[2m'
BOLD = '\033[1m'
RESET = '\033[0m'

def type_text(text, speed=0.015, color=CYBER_GREEN):
    """Simulates a terminal typewriter effect."""
    sys.stdout.write(color)
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(speed)
    sys.stdout.write(RESET + "\n")

def simulate_decryption():
    """Simulates a progress bar for cracking the hex code."""
    sys.stdout.write(f"{CYBER_CYAN}[*] Initializing quantum color matrix...{RESET}\n")
    time.sleep(0.4)
    sys.stdout.write(f"{CYBER_CYAN}[*] Bypassing hex-encryption...{RESET}\n")
    time.sleep(0.4)
    
    width = 40
    sys.stdout.write(f"{CYBER_GREEN}DECRYPTING: [")
    for i in range(width):
        sys.stdout.write("#")
        sys.stdout.flush()
        time.sleep(0.03)
    sys.stdout.write(f"] 100%{RESET}\n")
    time.sleep(0.3)
    print(f"{CYBER_CYAN}[+] Payload cracked successfully.{RESET}\n")
    time.sleep(0.2)

def clear_screen():
    os.system('clear')

def print_banner():
    banner = f"""{CYBER_GREEN}{BOLD}
    ╔════════════════════════════════════════════════════╗
    ║  _   _ _______  __  ___  ___  _  __  ___  ___  ___ ║
    ║ | |_| | __\ \/ /   |   \| __|/ \|  \| _ \|   \| _ \║
    ║ |  _  | _| >  <    | |) | _|| - | | |   /| |) | _/ ║
    ║ |_| |_|___/_/\_\   |___/|___|_|_|_|\_|_\_|___/|_|  ║
    ║                                                    ║
    ║      [ CYBER-OPTICS COLOR DECRYPTION PROTOCOL ]    ║
    ╚════════════════════════════════════════════════════╝{RESET}
    """
    print(banner)

def main():
    clear_screen()
    print_banner()
    
    # Input phase
    try:
        type_text("[?] Enter Target Hex Payload (e.g., #bc002d): ", speed=0.02, color=CYBER_CYAN)
        sys.stdout.write(ALERT_RED + ">> " + RESET)
        hex_input = input().strip()
    except KeyboardInterrupt:
        print(f"\n{ALERT_RED}[!] Abort sequence initiated. Exiting...{RESET}")
        sys.exit()

    if hex_input.startswith('#'):
        hex_input = hex_input[1:]
        
    if len(hex_input) != 6:
        print(f"\n{ALERT_RED}[!] ERROR: Invalid payload. 6-character hex required.{RESET}")
        sys.exit(1)

    print()
    simulate_decryption()

    # Data extraction
    r_hex, g_hex, b_hex = hex_input[0:2], hex_input[2:4], hex_input[4:6]

    try:
        r_dec, g_dec, b_dec = int(r_hex, 16), int(g_hex, 16), int(b_hex, 16)
    except ValueError:
        print(f"\n{ALERT_RED}[!] ERROR: Payload corrupted. Non-hex characters detected.{RESET}")
        sys.exit(1)

    r_bin, g_bin, b_bin = format(r_dec, '08b'), format(g_dec, '08b'), format(b_dec, '08b')
    r_dec_str, g_dec_str, b_dec_str = f"{r_dec:03}", f"{g_dec:03}", f"{b_dec:03}"

    bg_color = f"\033[48;2;{r_dec};{g_dec};{b_dec}m"
    
    # Output formatting
    border = f"{CYBER_GREEN}+{'-'*52}+{RESET}"
    
    clear_screen()
    print_banner()
    print(f"{CYBER_CYAN}TARGET ACQUIRED: #{hex_input.upper()}{RESET}\n")
    
    print(border)
    print(f"{CYBER_GREEN}|{RESET} {BOLD}VISUAL RENDER:{RESET}                                       {CYBER_GREEN}|{RESET}")
    print(f"{CYBER_GREEN}|{RESET} {bg_color}                                                  {RESET} {CYBER_GREEN}|{RESET}")
    print(f"{CYBER_GREEN}|{RESET} {bg_color}                                                  {RESET} {CYBER_GREEN}|{RESET}")
    print(border)
    
    print(f"{CYBER_GREEN}|{RESET} {BOLD}HEXADECIMAL VECTORS:{RESET}        [{CHANNEL_R}{r_hex}{RESET}] [{CHANNEL_G}{g_hex}{RESET}] [{CHANNEL_B}{b_hex}{RESET}]          {CYBER_GREEN}|{RESET}")
    print(border)
    
    print(f"{CYBER_GREEN}|{RESET} {BOLD}BINARY BITSTREAM:{RESET}     [{CHANNEL_R}{r_bin}{RESET}] [{CHANNEL_G}{g_bin}{RESET}] [{CHANNEL_B}{b_bin}{RESET}] {CYBER_GREEN}|{RESET}")
    print(border)
    
    print(f"{CYBER_GREEN}|{RESET} {BOLD}DECIMAL SIGNATURE:{RESET}          [{CHANNEL_R}{r_dec_str}{RESET}] [{CHANNEL_G}{g_dec_str}{RESET}] [{CHANNEL_B}{b_dec_str}{RESET}]         {CYBER_GREEN}|{RESET}")
    print(border)
    print(f"\n{CYBER_CYAN}[*] Decryption complete. Awaiting next command...{RESET}\n")

if __name__ == "__main__":
    main()
