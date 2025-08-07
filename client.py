# client.py

import socket
import threading
import json
import queue                # Kazi Code

MAX_CLIENTS = 4

class ClientConnection:
    def __init__(
        self,
        username,
        lobby_update_callback=None,
        lobby_fail_callback=None,
        lobby_success_callback=None,
        round_update_callback=None,     # Kazi Code
        seat_update_callback=None,      # Kazi Code
        game_over_callback=None,        # Kazi Code
        server_host='127.0.0.1',        # testing
        # server_host='165.227.45.38',   # final demo: Digital Ocean Droplet
        server_port=11888
    ):
        self.server_host = server_host
        self.server_port = server_port
        self.username = username
        self.lobby_update_callback = lobby_update_callback
        self.lobby_fail_callback = lobby_fail_callback
        self.lobby_success_callback = lobby_success_callback

        self.round_update_callback = round_update_callback      # Kazi Code
        self.seat_update_callback  = seat_update_callback       # Kazi Code
        self.game_over_callback    = game_over_callback         # Kazi Code

        self.sock = None
        self.out_q = queue.Queue()                              # Kazi Code

        # Start networking thread
        threading.Thread(target=self.connect_to_server, daemon=True).start()

    # Public helper to send any JSON message to the server
    def send(self, data):                                       # Kazi Code
        try:
            if self.sock:
                self.sock.sendall((json.dumps(data) + '\n').encode())
        except Exception as e:
            print(f"[Client] send() failed: {e}")

    def connect_to_server(self):
        try:
            # 1) Create and connect socket
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.server_host, self.server_port))

            # 2) Send username with newline
            self.sock.sendall((self.username + '\n').encode())  # Kazi Code

            buffer = ""
            while True:
                payload = self.sock.recv(1024).decode()
                if not payload:
                    break  # connection closed by server
                buffer += payload

                # 3) Process newline-delimited JSON messages
                while '\n' in buffer:
                    line, buffer = buffer.split('\n', 1)

                    if not line:
                        continue

                    message = json.loads(line)
                    msg_type = message.get("type")

                    # ---------- ROUTE BY MESSAGE TYPE --------------------- #
                    if msg_type == "lobby":
                        if self.lobby_update_callback:
                            self.lobby_update_callback(
                                message["player_count"],
                                message["users"]
                            )
                            if self.lobby_success_callback:
                                self.lobby_success_callback(True)
                                self.lobby_success_callback = None

                    elif msg_type == "round_start":             # Kazi Code
                        if self.round_update_callback:
                            self.round_update_callback(message)

                    elif msg_type == "seat_update":             # Kazi Code
                        if self.seat_update_callback:
                            seat_denied = message.get("denied")
                            if seat_denied == True:
                                self.seat_update_callback({
                                    **message,
                                    "denied": True
                                })
                            else:
                                self.seat_update_callback({
                                    **message,
                                    "denied": False
                                })

                    elif msg_type == "round_wait":              # Kazi Code: new
                        if self.round_update_callback:
                            self.round_update_callback(message)

                    elif msg_type == "round_over":              # Kazi Code
                        if self.round_update_callback:
                            self.round_update_callback(message)

                    elif msg_type == "game_over":               # Kazi Code
                        if self.game_over_callback:
                            self.game_over_callback(message)


        except Exception as e:
            print(f"Error connecting to server: {e}")
            if self.lobby_fail_callback:
                self.lobby_fail_callback(str(e))
        finally:
            if self.sock:
                try:
                    self.sock.close()
                except:
                    pass

    def disconnect(self):
        try:
            if self.sock:
                self.sock.shutdown(socket.SHUT_RDWR)
                self.sock.close()
        except Exception as e:
            print(f"[Client] Error during disconnect: {e}")
