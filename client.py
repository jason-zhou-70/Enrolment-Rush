import socket
import threading
import json

MAX_CLIENTS = 4


class ClientConnection:
    def __init__(self, username, server_host='127.0.0.1', server_port=11888, ): # TODO: REPLACE IP WITH SERVER IP
        self.server_host = server_host
        self.server_port = server_port
        self.username = username
        self.sock = None
        threading.Thread(target=self.connect_to_server, daemon=True).start()

    def connect_to_server(self):
        try:
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect((self.server_host, self.server_port))
            print("Connected to server")

            # Send this client's username to the server after connection
            client_socket.sendall(self.username.encode())

            # Wait for the server to tell us number of players and list of usernames
            buffer = ""
            while True:
                payload = client_socket.recv(1024).decode()

                buffer += payload

                while '\n' in buffer:
                    line, buffer = buffer.split('\n', 1)
                    try:
                        message = json.loads(line)
                        player_count = message['player_count']  # Number with player count
                        users = message['users']  # List of usernames ['user1', 'user2']...
                        print(f"Connected users ({player_count}/4): {users}")

                        if player_count == 4:
                            print("All players connected.")
                            # TODO: Start the game
                            client_socket.close()
                            return
                    except json.JSONDecodeError:
                        print("Failed to decode JSON:", line)

        except Exception as e:
            print(f"Error connecting to server: {e}")

