# CMPT 371 Summer 2025 - Group 9 Project

## 🔧 Changes Made (`# Kazi code` in scripts)

- `client.py` (or `client_connection.py`):
  - Added `lobby_update_callback` parameter to allow the GUI to respond to player lobby updates.
  - Replaced direct print statements with callback triggers to update the GUI.
  - Avoided closing the socket immediately after 4 players connect.

- `gui.py`:
  - Hooked `WaitingForPlayersScreen` to use the `network_update` callback.
  - Automatically transitions to the next screen when 4 players are connected.

- `socket_server.py`:
  - Sends player updates using newline-delimited JSON.
  - Removed `"4 clients connected"` raw string to prevent JSON parse issues.
  - Closes the server after exactly 4 players connect.

- All modified lines are marked with `# Kazi code` for traceability.

---

## ▶️ How to Run (Local Machine, Single Computer)

### 1. Activate Virtual Environment (if needed)
```powershell
cd path\to\CMPT371-Summer2025-Group9-Project
& .\.venv\Scripts\Activate.ps1
```

### 2. Run Server
```bash
python socket_server.py
```
Keep this terminal running.

### 3. Run 4 Clients (Each in a New Terminal)
Repeat the following 4 times in separate terminals:
```bash
python main.py
```

### 4. Result
- GUI will show waiting screen.
- As 4 clients connect, each will see:
  ```
  Connected users (1/4): [...]
  ...
  All players connected.
  ```
- The game will proceed when all are ready.

---

## ❗ Troubleshooting

- If clients freeze at “0/4” or fail to connect:
  - Make sure server is running.
  - Ensure `socket_server.py` is using port `11888` and not prematurely closing.
  - Delete `__pycache__` if switching between Python versions:
    ```bash
    del /s /q __pycache__
    ```

---

## 👤 Author of Fixes
- Contributions marked with `# Kazi code` by Kazi Boni Amin
