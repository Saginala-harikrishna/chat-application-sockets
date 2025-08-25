import socket
import threading

UDP_PORT = 5001

def receive_tcp(sock):
    while True:
        try:
            msg = sock.recv(1024).decode()
            if msg:
                # Highlight server announcements
                if msg.startswith("SERVER ANNOUNCEMENT:"):
                    print("\n***** " + msg + " *****\nYou: ", end="")
                else:
                    print("\n" + msg + "\nYou: ", end="")
        except:
            break

def receive_udp():
    """Listen to UDP broadcasts."""
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # Allow multiple clients
    udp_sock.bind(('', UDP_PORT))
    while True:
        data, _ = udp_sock.recvfrom(1024)
        print("\n***** " + data.decode() + " *****\nYou: ", end="")

def start_client():
    HOST = '127.0.0.1'
    PORT = 5000

    tcp_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    tcp_sock.connect((HOST, PORT))

    username = input(tcp_sock.recv(1024).decode())
    tcp_sock.send(username.encode())
    print(f"Connected as {username}!")

    threading.Thread(target=receive_tcp, args=(tcp_sock,), daemon=True).start()
    threading.Thread(target=receive_udp, daemon=True).start()

    while True:
        msg = input("You: ")
        if msg.lower() == "/quit":
            print("Disconnecting...")
            tcp_sock.close()
            break
        elif msg.lower() == "/help":
            print("Available commands:\n/quit - exit chat\n/help - show this message")
            continue
        tcp_sock.send(msg.encode())

if __name__ == "__main__":
    start_client()
