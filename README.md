# 🎓 Enrolment Rush!

## 📖 Introduction
Got frustrated by SFU’s course enrolment system?  
We did too — so we turned our pain into a game!  
**Enrolment Rush** is a fast-paced multiplayer game where players compete to “enrol” in the best courses before seats run out.  
Whoever racks up the most points before the rounds end… wins bragging rights (and maybe the imaginary degree).

---

## 🕹 Gameplay Overview
- **Players:** 2–4
- **Goal:** Select courses worth the most points before your opponents.
- **Rounds:** Limited number of rounds (`MAX_ROUNDS`).
- **Seats:** Each course has limited seats. First to click gets it.
- **Winning:**  
  - First player to hit the point threshold (`POINTS_TO_WIN`) wins instantly.  
  - If rounds run out, the player with the most points wins.

---

## 📦 Requirements
- **Python 3.10+**
- No external libraries needed (only built-in Python modules).

---

## 🚀 How to Run

### 1️⃣ Start the Server
On the **host machine**:
```bash
cd path\to\project
python socket_server.py
```
You should see:
```
Server listening on port 11888...
```

---

### 2️⃣ Start the Clients
On **each player’s machine**:
```bash
cd path\to\project
python main.py
```
You will see:
```
Game: Enrolment Rush!
Authors: Kazi Boni Amin, Cem Sezer, Colin Sun, Jason Zhou
CMPT 371 Summer 2025
```
Then:
- Enter your username.
- Wait in the lobby until the required number of players join.
- When the game starts, pick your courses quickly!

---

## ⚠ Notes
- The server **must** be running before any client connects.
- A maximum of **4 players** can join.
- Once the game starts, no new players can connect.
- If all players disconnect during the game, the server shuts down automatically.
- After the “Game Over” screen, the server closes and players can exit to the main menu.

---

## 🛠 File Structure
```
.
├── main.py            # Entry point for the client
├── gui.py             # Tkinter GUI screens
├── client.py          # Handles client-server networking
├── socket_server.py   # Main game server logic
├── utils.py           # Shared game constants (courses, colours, etc.)
└── README.md          # This file
```

---

## 👨‍💻 Authors
- **Kazi Boni Amin** – 301591325  
- **Cem Sezer** – 301237899  
- **Colin Sun** – 301467342  
- **Jason Zhou** – 301344058  

CMPT 371 – Summer 2025
