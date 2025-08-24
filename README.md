# Ghost

**A simple command-line tool to quickly add IP address and hostname mappings to your `/etc/hosts` file.**

Ghost streamlines the process of managing your local DNS entries by providing a clean, easy-to-use interface for adding new host mappings without manually editing the hosts file.

## Features

- **Simple CLI Interface**: Just provide an IP and hostname - Ghost handles the rest
- **Automatic File Handling**: Appends entries to `/etc/hosts` safely
- **Error Handling**: Clear error messages for permission issues and file problems
- **Cross-Platform**: Works on Linux, macOS, and other Unix-like systems
- **No Dependencies**: Pure Python with Click for argument parsing

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/EpicNerdGuy/Ghost.git
   cd Ghost
   ```

2. **Install dependencies**:
   ```bash
   pip install click
   ```

## Usage

### Basic Usage
```bash
python3 cli.py <IP_ADDRESS> <HOSTNAME>
```

### Examples
```bash
# Add a local development server
sudo python3 cli.py 127.0.0.1 myapp.local

# Add a remote server
sudo python3 cli.py 192.168.1.100 homeserver.lan

# Add multiple subdomains (run multiple times)
sudo python3 cli.py 10.0.0.50 api.dev
sudo python3 cli.py 10.0.0.50 dashboard.dev
sudo python3 cli.py 10.0.0.50 admin.dev
```

## Requirements

- **Python 3.6+**
- **Click library**: `pip install click`
- **Root/sudo privileges**: Required to modify `/etc/hosts`

## Important Notes

### Permissions
Ghost requires root privileges to modify `/etc/hosts`. Run with `sudo`:
```bash
sudo python3 cli.py 192.168.1.100 myserver.local
```

### Duplicate Entries
Ghost doesn't check for duplicate entries(YET). If you add the same IP/hostname combination multiple times, it will create duplicate lines in your hosts file.

### Multiple Hostnames for Same IP
You can add multiple hostnames pointing to the same IP address:
```bash
sudo python3 cli.py 127.0.0.1 app.local
sudo python3 cli.py 127.0.0.1 api.local
sudo python3 cli.py 127.0.0.1 admin.local
```

When doing reverse DNS lookups, the system will return the **first** hostname it finds for that IP.

## Development

### Project Structure
```
Ghost/
├── cli.py          # Main Python script
├── README.md       # This file
```

### Contributing
1. Fork the repository at https://github.com/EpicNerdGuy/Ghost
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Error Handling

Ghost provides clear error messages for common issues:

- **Permission Error**: "You don't have permission. Run with sudo."
- **File Not Found**: "/etc/hosts not found on your system."
- **General Errors**: Detailed error message for debugging

## Examples in Action

```bash
$ sudo python3 cli.py 127.0.0.1 myapp.local
   ▄██████▄     ▄█    █▄     ▄██████▄     ▄████████     ███     
  ███    ███   ███    ███   ███    ███   ███    ███ ▀█████████▄ 
  ███    █▀    ███    ███   ███    ███   ███    █▀     ▀███▀▀██ 
 ▄███         ▄███▄▄▄▄███▄▄ ███    ███   ███            ███   ▀ 
▀▀███ ████▄  ▀▀███▀▀▀▀███▀  ███    ███ ▀███████████     ███     
  ███    ███   ███    ███   ███    ███          ███     ███     
  ███    ███   ███    ███   ███    ███    ▄█    ███     ███     
  ████████▀    ███    █▀     ▀██████▀   ▄████████▀     ▄████▀   

[+] Welcome to Ghost
[+] Automatically adds any IP address and resolves it in /etc/hosts!
[+] Use -h or --help for more info

[+] Successfully written: 127.0.0.1 myapp.local
```

## Use Cases

- **Local Development**: Map development servers to friendly hostnames
- **Testing**: Point production domains to local/staging environments
- **Network Administration**: Quick hostname mappings for internal servers
- **Security Research**: Redirect domains for analysis (use responsibly)
- **Ad Blocking**: Block unwanted domains by pointing them to localhost

## Support

If you encounter issues or have questions:
1. Check the error messages - they're designed to be helpful
2. Ensure you're running with proper permissions (`sudo`)
3. Verify Python 3 and Click are installed
4. Open an issue on [GitHub](https://github.com/EpicNerdGuy/Ghost/issues) with details
