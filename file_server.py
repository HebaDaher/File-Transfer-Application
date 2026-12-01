# file_server.py
# TCP file server: clients can upload a file, download a file, or list the files
# stored in the server_files/ folder. Run: python3 file_server.py [port]

import os
import socket
import sys

from protocol import recv_file, recv_text, safe_filename, send_file, send_text

STORAGE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "server_files")
HOST = "0.0.0.0"
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 5001


def handle_client(client_socket):
    command = recv_text(client_socket).strip().lower()

    if command == "upload":
        filename = safe_filename(recv_text(client_socket))
        filepath = os.path.join(STORAGE_DIR, filename)
        size = recv_file(client_socket, filepath)
        send_text(client_socket, "OK")
        print(f"File uploaded: {filename} ({size} bytes)")

    elif command == "download":
        filename = safe_filename(recv_text(client_socket))
        filepath = os.path.join(STORAGE_DIR, filename)
        if os.path.isfile(filepath):
            send_text(client_socket, "OK")
            size = send_file(client_socket, filepath)
            print(f"File sent: {filename} ({size} bytes)")
        else:
            send_text(client_socket, "ERROR: file not found on server")

    elif command == "list":
        names = sorted(n for n in os.listdir(STORAGE_DIR)
                       if os.path.isfile(os.path.join(STORAGE_DIR, n)) and not n.startswith("."))
        send_text(client_socket, "\n".join(names))
        print(f"Listed {len(names)} file(s)")

    else:
        send_text(client_socket, "ERROR: unknown command")


def main():
    os.makedirs(STORAGE_DIR, exist_ok=True)

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print(f"Server listening on port {PORT}...")

    while True:
        client_socket, address = server_socket.accept()
        print(f"Client connected: {address}")
        try:
            with client_socket:
                handle_client(client_socket)
        except (ConnectionError, ValueError, OSError) as e:
            # One bad client must not stop the server.
            print(f"Error with {address}: {e}")
        print("Client disconnected.\n")


if __name__ == "__main__":
    main()
