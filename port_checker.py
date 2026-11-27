import socket

def check_port_status(host, port, timeout=2.0):
    """Checks if a specific TCP port on a target host is open or closed."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        try:
            result = sock.connect_ex((host, port))
            return result == 0
        except socket.gaierror:
            print(f"Error: Hostname '{host}' could not be resolved.")
            return None
        except socket.error as err:
            print(f"Socket error occurred: {err}")
            return None


def main():
    print("=== Port Status Checker ===")
    host = input("Enter target host/IP (press Enter for localhost 127.0.0.1): ").strip()
    if not host:
        host = "127.0.0.1"

    try:
        port_input = input("Enter port number to scan (1-65535): ").strip()
        port = int(port_input)
        if not (1 <= port <= 65535):
            print("Error: Port number must be between 1 and 65535.")
            return
    except ValueError:
        print("Error: Please enter a valid integer for the port number.")
        return

    print(f"\nScanning {host} on port {port}...")
    is_open = check_port_status(host, port)

    if is_open is True:
        print(f"Status: Port {port} on {host} is OPEN.")
    elif is_open is False:
        print(f"Status: Port {port} on {host} is CLOSED (or filtered).")


if __name__ == "__main__":
    main()
