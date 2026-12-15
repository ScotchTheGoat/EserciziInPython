import socket, threading, tkinter as tk

HOST, PORT = "10.10.12.90", 5000
conn = None
my_ip = ""

clients = []
lock = threading.Lock()

def show(text):
    box.config(state="normal")
    box.insert("end", text + "\n")
    box.see("end")
    box.config(state="disabled")

def receive(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                if role.get() == "server":
                    with lock:
                        if sock in clients:
                            clients.remove(sock)
                sock.close()
                root.after(0, show, "Connessione chiusa.")
                break
            
            messaggio = data.decode()
            root.after(0, show, messaggio)
            
            if role.get() == "server":
                broadcast(messaggio, sock)
        except OSError:
            break

def broadcast(messaggio, mittente=None):
    with lock:
        for client in clients:
            if client != mittente:
                try:
                    client.sendall(messaggio.encode())
                except OSError:
                    pass

def start():
    global conn, my_ip
    if role.get() == "server":
        server = socket.socket()
        server.bind((HOST, PORT))
        server.listen()
        
        # Imposta l'IP del server (se usi "0.0.0.0" come HOST, rileva l'IP reale della macchina)
        if HOST == "0.0.0.0":
            my_ip = socket.gethostbyname(socket.gethostname())
        else:
            my_ip = HOST
        
        root.after(0, show, f"Server avviato su {my_ip}. In attesa dei client...")
        root.after(0, entry.config, {"state": "normal"})
        
        while True:
            client_conn, client_address = server.accept()
            client_ip = client_address[0] # [0] prende solo l'IP escludendo la porta
            
            with lock:
                clients.append(client_conn)
            root.after(0, show, f"Client connesso da {client_ip}!")
            
            threading.Thread(target=receive, args=(client_conn,), daemon=True).start()
    else:
        conn = socket.socket()
        conn.connect((HOST, PORT))
        my_ip = conn.getsockname()[0] # [0] prende solo l'IP del client
        
        root.after(0, entry.config, {"state": "normal"})
        root.after(0, show, f"Connesso al server {HOST}! (Il tuo IP: {my_ip})")
        threading.Thread(target=receive, args=(conn,), daemon=True).start()        

def send():
    msg = entry.get()
    if msg:
        if role.get() == "server":
            # Ora il messaggio del server include il suo IP
            messaggio = f"Server {my_ip}: {msg}"
            broadcast(messaggio)
        else:
            # Il messaggio del client include il proprio IP
            messaggio = f"Client {my_ip}: {msg}"
            conn.sendall(messaggio.encode())
            
        show(f"Io {my_ip}: {msg}")
        entry.delete(0, "end")

def close():
    if conn:
        conn.close()
    root.destroy()

root = tk.Tk()
root.title("Chat socket")

role = tk.StringVar(value="client")
tk.Radiobutton(root, text="Client", variable=role, value="client").pack()
tk.Radiobutton(root, text="Server", variable=role, value="server").pack()

tk.Button(root, text="Avvia", command=lambda: threading.Thread(target=start, daemon=True).start()).pack()

box = tk.Text(root, width=50, height=14, state="disabled")
box.pack(pady=5)

entry = tk.Entry(root, state="disabled", width=35)
entry.pack(side="left", padx=5)
entry.bind("<Return>", lambda event: send())

tk.Button(root, text="Invia", command=send).pack(side="left")
tk.Button(root, text="Disconnetti", command=close).pack(side="left", padx=5)

root.protocol("WM_DELETE_WINDOW", close)
root.mainloop()
