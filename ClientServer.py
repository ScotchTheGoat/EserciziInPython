import socket
import threading
import tkinter as tk

HOST, PORT = "10.10.12.56", 5000
conn = None
clients = []
lock = threading.Lock()


def show(text):
    box.config(state="normal")
    box.insert("end", text + "\n")
    box.see("end")
    box.config(state="disabled")


def receive(c):
    while True:
        try:
            data = c.recv(1024)
            if not data:
                break
            messaggio = data.decode()
            root.after(0, show, messaggio)
            if role.get() == "server":
                broadcast(messaggio, c)
        except Exception:
            break

    if role.get() == "server":
        with lock:
            if c in clients:
                clients.remove(c)
        c.close()
        root.after(0, show, "Client disconnesso")
    else:
        root.after(0, show, "Disconnesso dal server")


def broadcast(messaggio, mittente=None):
    with lock:
        for client in clients:
            if client != mittente:
                try:
                    client.sendall(messaggio.encode())
                except Exception:
                    pass


def start():
    global conn
    if role.get() == "server":
        server = socket.socket()
        server.bind((HOST, PORT))
        server.listen()
        root.after(0, show, "In attesa del client...")
        while True:
            client_conn, _ = server.accept()
            with lock:
                clients.append(client_conn)
            root.after(0, show, "Client Connesso!")
            threading.Thread(
                target=receive, args=(client_conn,), daemon=True
            ).start()
    else:
        conn = socket.socket()
        conn.connect((HOST, PORT))
        root.after(0, lambda: entry.config(state="normal"))
        root.after(0, show, "Connesso!")
        threading.Thread(target=receive, args=(conn,), daemon=True).start()


def send():
    msg = entry.get()
    if msg:
        if role.get() == "server":
            messaggio = "Server: " + msg
            broadcast(messaggio)
        else:
            messaggio = "Client: " + msg
            if conn:
                conn.sendall(messaggio.encode())
        show("Io: " + msg)
        entry.delete(0, "end")


def close():
    if conn:
        conn.close()
    with lock:
        for c in clients:
            c.close()
    root.destroy()


root = tk.Tk()
root.title("chat.socket")

role = tk.StringVar(value="client")
tk.Radiobutton(root, text="Client", variable=role, value="client").pack()
tk.Radiobutton(root, text="Server", variable=role, value="server").pack()
tk.Button(
    root,
    text="Avvia",
    command=lambda: threading.Thread(target=start, daemon=True).start(),
).pack()

box = tk.Text(root, width=42, height=12, state="disabled")
box.pack()

entry = tk.Entry(root)
entry.pack(side="left", fill="x", expand=True)
tk.Button(root, text="Invia", command=send).pack(side="left")
tk.Button(root, text="Disconnetti", command=close).pack(side="left")

root.protocol("WM_DELETE_WINDOW", close)
root.mainloop()
