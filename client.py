import socket

def start_client():
    # Server configuration
    HOST = '127.0.0.1'  # Server IP
    PORT = 5000         # Server Port

    # Create TCP socket
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((HOST, PORT))
        print(f"Connected to server {HOST}:{PORT}")
    except ConnectionRefusedError:
        print("Could not connect to server. Make sure server.py is running.")
        return

    # Main loop to send messages
    try:
        while True:
            message = input("You: ")        # Waits for Enter
            if message.lower() == "/quit":  # Optional exit command
                print("Disconnecting from server...")
                break
            client_socket.sendall(message.encode())  # Send entire line
    except KeyboardInterrupt:
        print("\nExiting client.")
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()
