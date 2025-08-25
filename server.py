import socket
import threading

# Store connected clients as (conn, username) tuples
clients = []

def handle_client(conn, addr, username):
    """Handle messages from a single client."""
    print(f"{username} connected from {addr}")
    while True:
        try:
            message = conn.recv(1024).decode()
            if not message:
                break
            broadcast(f"{username}: {message}", conn)
        except ConnectionResetError:
            break

    print(f"{username} disconnected.")
    clients.remove((conn, username))
    conn.close()

def broadcast(message, sender_conn):
    """Send message to all clients except the sender."""
    for client, _ in clients:
        if client != sender_conn:
            try:
                client.send(message.encode())
            except:
                clients.remove((client, _))

def start_server():
    HOST = '127.0.0.1'
    PORT = 5000
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Server started on {HOST}:{PORT}, waiting for connections...")

    while True:
        conn, addr = server_socket.accept()
        # First message from client is the username
        conn.send("Enter your username: ".encode())
        username = conn.recv(1024).decode().strip()
        clients.append((conn, username))
        threading.Thread(target=handle_client, args=(conn, addr, username), daemon=True).start()

if __name__ == "__main__":
    start_server()
