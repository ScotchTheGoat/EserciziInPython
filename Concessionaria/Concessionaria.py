import tkinter as tk
from tkinter import filedialog
import random
import json
import threading
# utile per ottenere il percorso del file JSON e salvare i nuovi file nella stessa cartella
import os


# Aggiorna il numero di automobili impegnate in un test drive
def aggiorna():
    automobili = random.randint(0, 20)
    etichetta.config(text=f"Automobili impegnate in un test drive: {automobili}")
    finestra.after(1000, aggiorna)


# Elabora il file JSON
def elabora(percorso):

    with open(percorso, "r", encoding="utf-8") as file:
        dati = json.load(file)

    # Dizionario per raggruppare le automobili nuove Luxury per marca e modello
    risultati = {}
    # Lista che conterrà tutte le automobili usate
    usate = []

    for auto in dati["automobili"]:
        marca = auto["marca"]
        modello = auto["modello"]

        # Seleziona le automobili nuove, di categoria Luxury e con prezzo superiore a 40.000 euro
        if (auto["condizione"] == "Nuovo"
                and auto["categoria"] == "Luxury"
                and auto["prezzo"] > 40000):

            chiave = (marca, modello)

            # Se il modello è già presente, aggiorna quantità e valore totale
            if chiave in risultati:
                risultati[chiave]["quantita_disponibile"] += auto["quantita_disponibile"]
                risultati[chiave]["valore_totale"] += (
                    auto["prezzo"] * auto["quantita_disponibile"]
                )
            else:
                # Altrimenti crea una nuova voce nel report
                risultati[chiave] = {
                    "marca": marca,
                    "modello": modello,
                    "categoria": auto["categoria"],
                    "quantita_disponibile": auto["quantita_disponibile"],
                    "valore_totale": auto["prezzo"] * auto["quantita_disponibile"]
                }

        # Inserisce nella lista tutte le automobili usate, senza filtri
        if auto["condizione"] == "Usato":
            usate.append(auto)

    # Converte il dizionario in una lista, utile per il formato JSON
    report_luxury = list(risultati.values())

    # Salva il report delle automobili nuove Luxury
    percorso_output = os.path.join(
        os.path.dirname(percorso), "report_luxury_nuove.json"
    )

    with open(percorso_output, "w", encoding="utf-8") as file:
        json.dump({"report_luxury_nuove": report_luxury}, file, ensure_ascii=False, indent=2)

    # Salva il report di tutte le automobili usate
    percorso_output_usate = os.path.join(
        os.path.dirname(percorso), "report_auto_usate.json"
    )

    with open(percorso_output_usate, "w", encoding="utf-8") as file:
        json.dump({"report_auto_usate": usate}, file, ensure_ascii=False, indent=2)

    finestra.after(0, lambda: stato.config(
        text="Elaborazione completata! Creati entrambi i report."
    ))
    finestra.after(5000, lambda: stato.config(text="In attesa di un file..."))


# Avvia il thread secondario
def carica_file():
    percorso = filedialog.askopenfilename(
        filetypes=[("File JSON", "*.json")]
    )

    if percorso:
        stato.config(text="Elaborazione in corso...")

        thread = threading.Thread(target=elabora, args=(percorso,))
        thread.start()


# INTERFACCIA GRAFICA
finestra = tk.Tk()
finestra.title("Gestione Concessionaria")
finestra.geometry("450x250")

# In etichetta mostriamo il numero casuale di automobili in test drive
etichetta = tk.Label(finestra, text="", font=("Arial", 16))
etichetta.pack(pady=20)

bottone = tk.Button(finestra, text="Carica file JSON",
                    command=carica_file)
bottone.pack(pady=10)

stato = tk.Label(finestra, text="In attesa di un file...")
stato.pack(pady=10)

aggiorna()

finestra.mainloop()
