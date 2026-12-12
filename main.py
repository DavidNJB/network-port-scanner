import pyfiglet
import sys
import socket
from datetime import datetime

# Print an ASCII banner
ascii_banner = pyfiglet.figlet_format("PORT SCANNER")
print(ascii_banner)

# Check if the user provided a target as a command-line argument
#sys.argv = stores command line argument
if len(sys.argv) != 2:
    # If no argument is provided, prompt the user for a target IP or hostname
    target = input("Enter target hostname or IP: ").strip()

    # If the user still doesn't provide a target, exit the program
    if not target:
        print("No target provided. Exiting...")
        sys.exit(1)
else:
    # Use the provided command-line argument as the target
    target = sys.argv[1]

# Attempt to resolve the hostname to an IP address
try:
    target = socket.gethostbyname(target)
    print(f"Resolved target: {target}")  # Display the resolved IP address
except socket.gaierror as e:
    print("Hostname could not be resolved!", e)
    sys.exit(1)  # Exit if the hostname resolution fails

# Display scanning information
print("-" * 50)
print(f"Scanning Target: {target}")
print(f"Scanning started at: {datetime.now()}")
print("-" * 50)

# Set a timeout for socket connections (1 second per connection attempt)
socket.setdefaulttimeout(1)

try:
    # Scan ports in the range 1-65534 (excluding 65535)
    for port in range(1, 65535):
        # Create a new socket object using IPv4 (AF_INET) and TCP (SOCK_STREAM)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            result = s.connect_ex((target, port))  # Attempt to connect

            if result == 0:
                print(f"Port {port} is open")

except KeyboardInterrupt:
    print("\nExiting Program!") 
    sys.exit(1)

except socket.error as e:
    print("\nServer not responding!", e)  # Handle cases where the target is unreachable
    sys.exit(1)
