# socket_server.py


import socket
import threading
import json
import shutil
import os
import atexit


HOST = '0.0.0.0'
PORT = 11888

# Clients list will be populated with (conn, username)
clients = []
clients_lock = threading.Lock()
MAX_CLIENTS = 4


def cleanup_pycache():
    """Remove __pycache__ directories when program exits"""
    for root, dirs, files in os.walk('.'):
        for d in dirs[:]:  # Use slice copy to avoid modification during iteration
            if d == '__pycache__':
                pycache_path = os.path.join(root, d)
                try:
                    shutil.rmtree(pycache_path)
                    print(f"Cleaned up: {pycache_path}")
                except Exception as e:
                    print(f"Could not remove {pycache_path}: {e}")

# This line runs immediately when the script starts
atexit.register(cleanup_pycache)


# Called when a new client connects
# Updates each client currently connected with number of players waiting and their usernames
def update_clients():
    with clients_lock:
        usernames = [username for _, username in clients]
        payload = {
            "type": "player_count_update",
            "player_count": len(usernames),
            "users": usernames
        }
        message = (json.dumps(payload) + '\n').encode()

        for conn, _ in clients:
            try:
                conn.sendall(message)
            except:
                pass


# A thread is created in main() to run this function
# Handles the client connection by receiving a username, appending to the client list, and waits for all clients to connect
# Once connected, it updates each client using update_clients()
# There should be 4 separate threads running this function, each handling their own client
# TODO: Start the game instead of sending message to client
def handle_connection(conn, addr):
    try:
        buffer = ""
        username_received = False
        while not username_received:
            payload = conn.recv(1024).decode()
            if not payload:
                break
            buffer += payload
            while '\n' in buffer:
                line, buffer = buffer.split('\n', 1)
                try:
                    message = json.loads(line)
                    message_type = message.get("type", "")
                    username = ""
                    if message_type == "username":
                        username = message.get("username", "")
                        print(f"{username} has connected from {addr}")
                        username_received = True
                except json.JSONDecodeError:
                    print("Failed to decode username JSON", line)

    except Exception as e:
        print(f"Error receiving username from {addr}")

    with clients_lock:
        clients.append((conn, username))

    update_clients()

    try:
        while True:
            with clients_lock:
                if len(clients) == MAX_CLIENTS:
                    break

            conn.settimeout(0.3)  # 0.3 seconds seems like a good interval

            try:
                test_data = conn.recv(1)
                if not test_data:
                    raise ConnectionResetError("Client has been disconnected")
            except socket.timeout:
                continue
            except (ConnectionResetError, ConnectionAbortedError, OSError):
                raise

    except Exception as e:  #
        print(f"[SERVER] {username} disconnected: {e}")
        with clients_lock:
            clients[:] = [(c, u) for (c, u) in clients if c != conn]
        update_clients()
        return

    try:
        conn.sendall(b"4 clients connected")
    except Exception as e:
        print(f"Error sending to {addr}: {e}")
    finally:
        conn.close()


def main():
    print(f"Server is listening on port {PORT}...")
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen()

    # Accept connections until 4 clients have connected
    while True:
        conn, addr = server_socket.accept()
        threading.Thread(target=handle_connection, args=(conn, addr), daemon=True).start()
        if len(clients) < MAX_CLIENTS:
            continue
        else:
            break

    # TODO: Start the game?
    print("Clients have been connected. Closing server...")
    server_socket.close()


if __name__ == "__main__":
    main()