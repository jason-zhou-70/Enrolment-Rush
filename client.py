import socket
import threading
import json

MAX_CLIENTS = 4


class ClientConnection:
    # original: def __init__(self, username, server_host='127.0.0.1', server_port=11888, ):
    def __init__(self, username, lobby_update_callback=None, lobby_fail_callback=None, lobby_success_callback=None, server_host='127.0.0.1', server_port=11888):  # Kazi/Colin code: added callback param
        self.server_host = server_host  # Kazi code
        self.server_port = server_port  # Kazi code
        self.username = username
        self.lobby_update_callback = lobby_update_callback  # Kazi code: store callback
        self.lobby_fail_callback = lobby_fail_callback # Colin code: callback prevents gui from advancing in case of connection error
        self.lobby_success_callback = lobby_success_callback # Colin code: callback triggers the next screen if connection is established
        self.sock = None
        threading.Thread(target=self.connect_to_server, daemon=True).start()

    def connect_to_server(self):
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.server_host, self.server_port))
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client_socket.connect((self.server_host, self.server_port))
            print("Connected to server")  # Kazi code: debug

            # Send this client's username to the server after connection
            username_payload = {
                "type": "username",
                "username": self.username
            }
            username_message = (json.dumps(username_payload) + '\n').encode()
            client_socket.sendall(username_message)

            buffer = ""
            while True:
                payload = client_socket.recv(1024).decode()
                if not payload:
                    break  # Kazi code: connection closed

                buffer += payload

                while '\n' in buffer:
                    line, buffer = buffer.split('\n', 1)
                    try:
                        message = json.loads(line)
                        # old unsafe access:
                        # player_count = message['player_count']
                        # users = message['users']
                        message_type = message.get("type", "")
                        if message_type == "player_count_update":
                            player_count = message.get('player_count', 0)  # Kazi code: safe extraction
                            users = message.get('users', [])  # Kazi code

                            # notify GUI if callback provided
                            if self.lobby_update_callback:  # Kazi code
                                print("Kazi debug: invoking callback with", player_count, users)  # Kazi code
                                self.lobby_update_callback(player_count, users)  # Kazi code
                            else:
                                print("Kazi debug: no callback provided")  # Kazi code

                            if self.lobby_success_callback:
                                self.lobby_success_callback(True)
                                self.lobby_success_callback = None # Prevents duplicate calls

                            print(f"Connected users ({player_count}/{MAX_CLIENTS}): {users}")  # Kazi code

                            if player_count == MAX_CLIENTS:
                                print("All players connected.")  # Kazi code: signal
                                # original behavior (removed): client_socket.close(); return
                                # Kazi code: let GUI control the flow
                    except json.JSONDecodeError:
                        print("Failed to decode JSON:", line)
        except Exception as e:
            print(f"Error connecting to server: {e}")
            if self.lobby_fail_callback: # Colin code: send error to GUI
                self.lobby_fail_callback(str(e))
        finally:
            try:
                client_socket.close()
            except:
                pass

    def disconnect(self):
        try:
            if self.sock:
                self.sock.shutdown(socket.SHUT_RDWR)
                self.sock.close()
        except Exception as e: # Ngl I don't see how this could ever happen but catch case for if client can't disconnect
            print(f"[Client] Error during disconnect: {e}")
