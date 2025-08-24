#!/usr/bin/env python3
import click

def banner():
    ascii_banner = r"""
   ▄██████▄     ▄█    █▄     ▄██████▄     ▄████████     ███     
  ███    ███   ███    ███   ███    ███   ███    ███ ▀█████████▄ 
  ███    █▀    ███    ███   ███    ███   ███    █▀     ▀███▀▀██ 
 ▄███         ▄███▄▄▄▄███▄▄ ███    ███   ███            ███   ▀ 
▀▀███ ████▄  ▀▀███▀▀▀▀███▀  ███    ███ ▀███████████     ███     
  ███    ███   ███    ███   ███    ███          ███     ███     
  ███    ███   ███    ███   ███    ███    ▄█    ███     ███     
  ████████▀    ███    █▀     ▀██████▀   ▄████████▀     ▄████▀   
    """
    print(ascii_banner)
    print("[+] Welcome to Ghost")
    print("[+] Automatically adds any IP address and resolves it in /etc/hosts!")
    # print("[+] Use -h or --help for more info\n")

@click.command()
@click.argument("ip")
@click.argument("name")
def cli(ip, name):
    """Add an IP and hostname into /etc/hosts"""
    entry = f"{ip} {name}\n"
    try:
        with open("/etc/hosts", "a") as f:
            f.write(entry)
        print(f"[+] Successfully written: {ip} {name}")
    except PermissionError:
        print("[-] Error: You don't have permission. Run with sudo.")
    except FileNotFoundError:
        print("[-] Error: /etc/hosts not found on your system.")
    except Exception as e:
        print(f"[-] Something messed up: {e}")

if __name__ == "__main__":
    banner()
    cli()