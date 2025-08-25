import socket
import threading

def receive_messages(sock):
    """Listen to messages from server."""
    while True:
        try:
            message = sock.recv(1024).decode()
            if message:
                print("\n" + message + "\nYou: ", end="")
        except:
            break

def start_client():
    HOST = '127.0.0.1'
    PORT = 5000

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((HOST, PORT))

    # Receive prompt for username from server
    prompt = client_socket.recv(1024).decode()
    username = input(prompt)
    client_socket.send(username.encode())

    print(f"Connected to server as {username}!")

    # Start thread to receive messages
    threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

    # Main loop to send messages
    while True:
        message = input("You: ")
        if message.lower() == "/quit":
            print("Disconnecting...")
            break
        client_socket.send(message.encode())

    client_socket.close()

if __name__ == "__main__":
    start_client()
