import socket

def port_scanner(target_ip, port_range):
    print(f"Scanning Target: {target_ip}")
    print("-" * 30)
    
    for port in range(1, port_range + 1):
        # Create a socket object (AF_INET = IPv4, SOCK_STREAM = TCP)
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Set a timeout so the script doesn't hang on closed ports
        s.settimeout(0.5)
        
        # Attempt to connect to the port
        result = s.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"Port {port}: OPEN")
        
        s.close()

# Example usage: Scan the first 100 ports of a local address
# 127.0.0.1 is your own computer (localhost)
target = "127.0.0.1"
port_scanner(target, 100)
