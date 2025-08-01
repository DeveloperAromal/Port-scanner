import os
import nmap
from urllib.parse import urlparse
from colorama import Fore, Style, init

init(autoreset=True)

def port_scanner(target: str) -> str:
    print(Fore.LIGHTRED_EX + "\n[*] Target acquired...")
    print(Fore.YELLOW + "[~] Locking on to coordinates:", target)
    print(Fore.LIGHTMAGENTA_EX + "[*] Initializing FirePort — Stealth Mode Enabled\n")

    parse = urlparse(target)
    target = parse.netloc if parse.netloc else parse.path
    target = target.replace("https://", "").replace("http://", "").strip()
    
    port_data_path = os.path.join("src/data", "port-list.txt")

    try:
        with open(port_data_path, "r") as f:
            port_list = f.read().splitlines()
            ports = ",".join(port_list)
            print(Fore.GREEN + f"[+] Loaded {len(port_list)} ports from port-list.txt")
    except FileNotFoundError:
        err_msg = f"[!] ERROR: port-list.txt not found at {port_data_path}"
        print(Fore.RED + err_msg)
        return err_msg

    nm = nmap.PortScanner()
    output = []

    try:
        print(Fore.CYAN + f"\n[*] Launching stealth SYN scan on {target}...\n")
        nm.scan(target, ports, arguments="-sS -T4")

        for host in nm.all_hosts():
            output.append(Fore.LIGHTCYAN_EX + f"[+] Host: {host}")
            output.append(f"    Hostname : {nm[host].hostname()}")
            output.append(f"    State    : {nm[host].state()}")

            for proto in nm[host].all_protocols():
                output.append(f"    Protocol : {proto}")
                lport = nm[host][proto].keys()

                for p in sorted(lport):
                    state = nm[host][proto][p]['state']
                    color = Fore.GREEN if state == 'open' else Fore.RED
                    output.append(color + f"    Port {p}/{proto} : {state}")

        result = "\n".join(output)
        print("\n" + result)
        print(Fore.LIGHTYELLOW_EX + "\n[+] FirePort scan complete.")
        return result

    except Exception as e:
        err_msg = f"[!] ERROR: FirePort scan failed: {str(e)}"
        print(Fore.RED + err_msg)
        return err_msg
