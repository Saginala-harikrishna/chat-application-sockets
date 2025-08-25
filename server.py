import socket
import threading

# Store connected clients
clients = []

def handle_client(conn, addr):
    """Handle messages from a single client."""
    print(f"New connection from {addr}")
    while True:
        try:
            message = conn.recv(1024)
            if not message:
                break  # client disconnected
            broadcast(message, conn)
        except ConnectionResetError:
            break

    print(f"Connection closed: {addr}")
    clients.remove(conn)
    conn.close()

def broadcast(message, sender_conn):
    """Send message to all clients except the sender."""
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message)
            except:
                clients.remove(client)

def start_server():
    HOST = '127.0.0.1'
    PORT = 5000
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen()
    print(f"Server started on {HOST}:{PORT}, waiting for connections...")

    while True:
        conn, addr = server_socket.accept()
        clients.append(conn)
        threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()

if __name__ == "__main__":
    start_server()
