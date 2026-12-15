import tkinter as tk
import time
import threading

def avvia_download():
    nome_film = entry_film.get().strip()
    if not nome_film:
        return

    entry_film.delete(0, tk.END)
    
    thread = threading.Thread(target=esegui_ciclo, args=(nome_film,))
    thread.start()

def esegui_ciclo(nome_film):
    txt_log.insert(tk.END, "Inizio download...\n")
    
    for i in range(101):
        txt_log.insert(tk.END, f"{i}%\n")
        txt_log.see(tk.END)
        time.sleep(0.04)
        
    txt_log.insert(tk.END, f"Fine download\nIl film \"{nome_film}\" è stato scaricato con successo!\n")

root = tk.Tk()
root.title("Download")
root.geometry("550x550")

lbl_istruzioni = tk.Label(root, text="Inserisci il titolo del film:")
lbl_istruzioni.pack(pady=10)

entry_film = tk.Entry(root, width=35)
entry_film.pack(pady=5)

btn_download = tk.Button(root, text="Avvia Download", command=avvia_download)
btn_download.pack(pady=10)

txt_log = tk.Text(root, width=60, height=22)
txt_log.pack(pady=10)

root.mainloop()
