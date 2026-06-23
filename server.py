import socket

HOST = "127.0.0.1"
PORT = 9999

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((HOST, PORT))
        server.listen(1)

        print(f"Notification Server listening on {HOST}:{PORT}")

        while True:
            connection, address = server.accept()
            with connection:
                message = connection.recv(1024).decode("utf-8")
                if message:
                    print(f"Notification received from {address}: {message}")

if __name__ == "__main__":
    start_server()
