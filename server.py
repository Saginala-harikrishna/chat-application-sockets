import socket
import threading

clients = []

# UDP broadcast address & port
UDP_PORT = 5001
BROADCAST_IP = '127.0.0.1'  # For LAN broadcast, use '255.255.255.255'

def handle_client(conn, addr, username):
    """Handle TCP messages from a client."""
    print(f"{username} connected from {addr}")
    while True:
        try:
            message = conn.recv(1024).decode()
            if not message:
                break
            broadcast_tcp(f"{username}: {message}", conn)
        except ConnectionResetError:
            break

    print(f"{username} disconnected.")
    clients.remove((conn, username))
    conn.close()

def broadcast_tcp(message, sender_conn):
    """Send message to all TCP clients except sender."""
    for client, _ in clients:
        if client != sender_conn:
            try:
                client.send(message.encode())
            except:
                clients.remove((client, _))

def udp_broadcast(message):
    """Send message via UDP to all clients."""
    udp_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    udp_sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
    udp_sock.sendto(message.encode(), (BROADCAST_IP, UDP_PORT))
    udp_sock.close()
    print(f"UDP broadcast sent: {message}")

def start_server():
    HOST = '127.0.0.1'
    PORT = 5000
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Server started on {HOST}:{PORT}, waiting for TCP connections...")

    # Thread to listen for server commands (e.g., broadcast)
    def server_commands():
        while True:
            cmd = input("Server Command: ")
            if cmd.startswith("/broadcast "):
                message = cmd.replace("/broadcast ", "")
                broadcast_tcp(f"SERVER ANNOUNCEMENT: {message}", None)
                udp_broadcast(f"SERVER ANNOUNCEMENT: {message}")
            elif cmd == "/help":
                print("Commands:\n/broadcast <msg> - send announcement\n/help - list commands\n")

    threading.Thread(target=server_commands, daemon=True).start()

    while True:
        conn, addr = server_socket.accept()
        conn.send("Enter your username: ".encode())
        username = conn.recv(1024).decode().strip()
        clients.append((conn, username))
        threading.Thread(target=handle_client, args=(conn, addr, username), daemon=True).start()

if __name__ == "__main__":
    start_server()
