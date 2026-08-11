import socket
import subprocess
import platform


# Check internet connectivity
def check_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True
    except OSError:
        return False


# Check DNS resolution
def check_dns():
    try:
        ip = socket.gethostbyname("google.com")
        return ip
    except socket.gaierror:
        return None


# Find local IP address
def get_local_ip():
    try:
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)

        # Sometimes this returns 127.0.0.1
        # So we use another method to find the actual local IP.
        if ip.startswith("127."):
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()

        return ip

    except OSError:
        return "Unable to find IP"


# Ping Google
def ping_test():
    try:
        system = platform.system()

        if system == "Windows":
            command = ["ping", "-n", "1", "google.com"]
        else:
            command = ["ping", "-c", "1", "google.com"]

        result = subprocess.run(
            command,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )

        return result.returncode == 0

    except Exception:
        return False


# Main program
print("=" * 40)
print("       NETWORK DIAGNOSTIC TOOL")
print("=" * 40)

# 1. Internet Check
print("\n[1] Checking Internet Connectivity...")

internet = check_internet()

if internet:
    print("    Status: Connected")
else:
    print("    Status: Not Connected")


# 2. DNS Check
print("\n[2] Checking DNS Resolution...")

dns_ip = check_dns()

if dns_ip:
    print("    google.com ->", dns_ip)
    print("    Status: Successful")
else:
    print("    Status: Failed")


# 3. Local IP
print("\n[3] Finding Local IP Address...")

local_ip = get_local_ip()

print("    Local IP:", local_ip)


# 4. Ping Test
print("\n[4] Running Ping Test...")

ping = ping_test()

if ping:
    print("    Ping Status: Successful")
else:
    print("    Ping Status: Failed")


# Final report
print("\n" + "=" * 40)
print("          NETWORK STATUS")
print("=" * 40)

print("Internet :", "Connected" if internet else "Not Connected")
print("DNS      :", "Working" if dns_ip else "Not Working")
print("IP       :", local_ip)
print("Ping     :", "Successful" if ping else "Failed")

if internet and dns_ip and ping:
    print("Status   : GOOD")
else:
    print("Status   : CHECK NETWORK")

print("=" * 40)
print("       Diagnostic Complete")
print("=" * 40)
