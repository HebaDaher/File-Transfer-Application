# protocol.py
# Small helpers shared by the client and the server.
#
# TCP is a byte stream, not a sequence of messages: two send() calls can arrive
# in one recv(), and one send() can arrive split across several recv() calls.
# So every text field is sent as a 4-byte length followed by its UTF-8 bytes,
# and file contents are sent after an 8-byte size. The receiver always reads
# exactly the number of bytes it was told to expect.

import os
import struct

CHUNK_SIZE = 4096


def recv_exact(sock, n):
    """Read exactly n bytes, or raise ConnectionError if the peer disconnects."""
    buf = bytearray()
    while len(buf) < n:
        part = sock.recv(min(CHUNK_SIZE, n - len(buf)))
        if not part:
            raise ConnectionError("connection closed before all data arrived")
        buf.extend(part)
    return bytes(buf)


def send_text(sock, text):
    data = text.encode("utf-8")
    sock.sendall(struct.pack("!I", len(data)) + data)


def recv_text(sock, max_len=4096):
    (length,) = struct.unpack("!I", recv_exact(sock, 4))
    if length > max_len:
        raise ValueError("text field too long")
    return recv_exact(sock, length).decode("utf-8")


def send_file(sock, path):
    size = os.path.getsize(path)
    sock.sendall(struct.pack("!Q", size))
    with open(path, "rb") as f:
        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break
            sock.sendall(chunk)
    return size


def recv_file(sock, path):
    (size,) = struct.unpack("!Q", recv_exact(sock, 8))
    received = 0
    with open(path, "wb") as f:
        while received < size:
            chunk = sock.recv(min(CHUNK_SIZE, size - received))
            if not chunk:
                raise ConnectionError("connection closed during file transfer")
            f.write(chunk)
            received += len(chunk)
    return size


def safe_filename(name):
    """Keep only the file name, so a request like '../../etc/passwd' cannot
    read or write outside the server's folder."""
    name = os.path.basename(name.replace("\\", "/")).strip()
    if name in ("", ".", ".."):
        raise ValueError("invalid file name")
    return name
