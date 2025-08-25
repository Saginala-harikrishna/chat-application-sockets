import socket

def start_server():
    # Define server address and port
    HOST = '127.0.0.1'   # Localhost
    PORT = 5000          # Port number

    # Create TCP socket (SOCK_STREAM means TCP)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the socket to address and port
    server_socket.bind((HOST, PORT))

    # Start listening for incoming connections (1 means queue size)
    server_socket.listen(1)
    print(f"Server started on {HOST}:{PORT}, waiting for a connection...")

    # Accept a single connection
    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")

    # Receive messages from the client
    while True:
        data = conn.recv(1024)   # buffer size 1024 bytes
        if not data:
            break  # Client closed connection
        print("Client:", data.decode())

    # Close the connection
    conn.close()
    server_socket.close()

if __name__ == "__main__":
    start_server()
