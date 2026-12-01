# file_client.py
# Command-line client for file_server.py.
# Run: python3 file_client.py  (it asks for the server IP and the command)

import os
import socket

from protocol import recv_file, recv_text, safe_filename, send_file, send_text

DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "client_files")
PORT = 5001


def main():
    os.makedirs(DOWNLOAD_DIR, exist_ok=True)

    host = input("Enter server IP (e.g., 127.0.0.1 for local): ").strip() or "127.0.0.1"
    command = input("Enter 'upload', 'download' or 'list': ").strip().lower()

    if command == "upload":
        filepath = input("Enter path of file to upload: ").strip()
        if not os.path.isfile(filepath):
            print("ERROR: that file does not exist.")
            return

    with socket.create_connection((host, PORT)) as client_socket:
        print("Connected to server.")
        send_text(client_socket, command)

        if command == "upload":
            send_text(client_socket, os.path.basename(filepath))
            size = send_file(client_socket, filepath)
            reply = recv_text(client_socket)
            if reply == "OK":
                print(f"File uploaded successfully: {os.path.basename(filepath)} ({size} bytes)")
            else:
                print(reply)

        elif command == "download":
            filename = safe_filename(input("Enter the file name to download: "))
            send_text(client_socket, filename)
            reply = recv_text(client_socket)
            if reply == "OK":
                size = recv_file(client_socket, os.path.join(DOWNLOAD_DIR, filename))
                print(f"File downloaded successfully: {filename} ({size} bytes) -> client_files/")
            else:
                print(reply)

        elif command == "list":
            names = recv_text(client_socket, max_len=10_000_000)
            print("Files on the server:")
            print(names if names else "(none)")

        else:
            print(recv_text(client_socket))

    print("Connection closed.")


if __name__ == "__main__":
    main()
