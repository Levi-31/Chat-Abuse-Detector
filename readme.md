# 🚀 Real-Time Chat Application with Trie-Based Abuse Detection

## 📌 Overview

This project is a **real-time chat application** built using **Flask and Socket.IO**, enhanced with an **abuse detection system powered by a Trie data structure**.

Messages sent by users are scanned in real-time, and any abusive content is **masked dynamically** before being broadcast to other users.

This project demonstrates a strong combination of:

* Real-time communication
* Efficient string matching (DSA)
* Clean frontend interaction

---

## 🎯 Features

* 💬 Real-time messaging using WebSockets (Socket.IO)
* 👥 Multi-user chat support (multiple tabs/users)
* 🧠 Trie-based abuse word detection
* 🔤 Case-insensitive filtering
* ✂️ Smart masking (first letter visible, rest masked)
* 🎨 Chat UI with sender/receiver message bubbles
* ⚡ Live message broadcasting
* 📊 Instrumentation for time & step complexity analysis

---

## 🧠 Use Case

This system is useful for:

* Social media platforms
* Online gaming chats
* Live streaming moderation
* Community forums
* Customer support chat systems

👉 It showcases how **real-time moderation can be implemented efficiently and safely**.

---

## 🏗️ Architecture

Client (Browser)
→ Socket.IO (WebSocket connection)
→ Flask Backend
→ Trie-based Abuse Detection
→ Masked Message Broadcast

---

## ⚙️ Tech Stack

* **Backend:** Python, Flask, Flask-SocketIO
* **Frontend:** HTML, CSS, JavaScript
* **Data Structure:** Trie
* **Protocol:** WebSockets (Socket.IO)

---

## 📁 Project Structure

chat-app/
│── app.py                # Flask + Socket.IO server
│── trie.py              # Trie implementation
│── abuse_words.py       # Abuse word list
│── templates/
│     └── index.html     # Frontend UI
│── README.md

---

## 🧠 Abuse Detection Logic

### Why Trie?

* Efficient prefix matching
* Avoids repeated substring checks
* Better scalability than naive search

### Current Complexity

* Insert: O(W × L)
* Search: O(n × L)

Where:

* n = message length
* L = max word length
* W = number of abuse words

---

## 🔍 Masking Strategy

Instead of fully hiding abusive words:

stupid → s*****
ugly   → u***

👉 Keeps messages readable while censoring harmful content.

---

## 🔤 Case Insensitivity

* Abuse words stored in lowercase
* Input normalized using `.lower()` / `.casefold()`
* Original casing preserved in output

---

## 🚀 How to Run Locally

### 1. Clone the repository

git clone <your-repo-url>
cd chat-app

---

### 2. Create virtual environment (recommended)

python3 -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

---

### 3. Install dependencies

pip install flask flask-socketio eventlet

---

### 4. Run the application

python app.py

---

### 5. Open in browser

http://127.0.0.1:5000

---

## 🧪 Testing

### Multi-user test

* Open multiple tabs
* Enter different usernames
* Send messages

---

### Abuse detection test

Input:
You are STUPID

Output:
You are S*****

---

## 📊 Performance Validation

The system includes debug instrumentation to track:

* Number of Trie operations
* Execution time

This helps validate:

Time Complexity ≈ O(n × L)

---

## 🔥 Future Improvements

### 1. Aho-Corasick Algorithm

Upgrade Trie to achieve **O(n)** matching across multiple patterns.

---

### 2. Word Boundary Detection

Avoid false positives (e.g., "bad" inside "badge").

---

### 3. Persistent Storage

Store messages using:

* MongoDB
* PostgreSQL

---

### 4. Scalability

* Redis Pub/Sub
* Horizontal scaling
* Load balancing

---

### 5. UI Enhancements

* Typing indicators
* Online users list
* Message timestamps
* Dark mode

---

### 6. Authentication

* JWT-based login
* User sessions

---

## 💡 Interview Talking Points

* Why Trie over naive string matching?
* How to optimize to O(n)? (Aho-Corasick)
* Handling real-time WebSocket systems
* Scaling chat systems
* Trade-offs in filtering approaches

---

## 🏁 Conclusion

This project demonstrates:

* Real-time system design
* Efficient string processing using Trie
* Practical abuse detection
* Full-stack integration

👉 A strong combination of **DSA + backend + system design**

---

## 👨‍💻 Author

Sarthak Shukla
