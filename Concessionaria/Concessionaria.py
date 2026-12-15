
import json
import os
import random
import tkinter as tk
from tkinter import filedialog, messagebox


def genera_report(percorso_file):
    try:
        with open(percorso_file, "r", encoding="utf-8") as file:
            dati = json.load(file)

        automobili = dati["automobili"]
        risultati = {}
        auto_usate = []

        for auto in automobili:
            if (auto["condizione"] == "Nuovo"
                    and auto["categoria"] == "Luxury"
                    and auto["prezzo"] > 40000):

                chiave = (auto["marca"], auto["modello"])

                quantita = auto["quantita_disponibile"]
                valore = auto["prezzo"] * quantita

                if chiave in risultati:
                    risultati[chiave]["quantita_disponibile"] += quantita
                    risultati[chiave]["valore_totale"] += valore

                else:
                    risultati[chiave] = {
                        "marca": auto["marca"],
                        "modello": auto["modello"],
                        "categoria": auto["categoria"],
                        "quantita_disponibile": quantita,
                        "valore_totale": valore
                    }

            if auto["condizione"] == "Usato":
                auto_usate.append(auto)

        report_luxury = list(risultati.values())

        cartella = os.path.dirname(os.path.abspath(percorso_file))

        percorso_luxury = os.path.join(
            cartella, "report_luxury_nuove.json"
        )

        percorso_usate = os.path.join(
            cartella, "report_auto_usate.json"
        )

        with open(percorso_luxury, "w", encoding="utf-8") as file:
            json.dump(report_luxury, file, indent=4, ensure_ascii=False)

        with open(percorso_usate, "w", encoding="utf-8") as file:
            json.dump(auto_usate, file, indent=4, ensure_ascii=False)

        return len(report_luxury), len(auto_usate)

    except Exception as errore:
        messagebox.showerror("Errore", str(errore))
        return None


def seleziona_file():
    percorso = filedialog.askopenfilename(
        title="Seleziona il file JSON",
        filetypes=[("File JSON", "*.json")]
    )

    if percorso:
        risultato = genera_report(percorso)

        if risultato is not None:
            numero_luxury, numero_usate = risultato

            messagebox.showinfo(
                "Operazione completata",
                f"Report generati correttamente!\n\n"
                f"Gruppi Luxury nuove: {numero_luxury}\n"
                f"Automobili usate: {numero_usate}\n\n"
                f"File salvati nella cartella del JSON originale."
            )


def aggiorna_test_drive():
    numero = random.randint(0, 10)

    etichetta_test_drive.config(
        text=f"Automobili impegnate in un test drive: {numero}"
    )

    finestra.after(3000, aggiorna_test_drive)


finestra = tk.Tk()

finestra.title("Gestione Concessionaria")
finestra.geometry("550x350")
finestra.resizable(False, False)
finestra.configure(bg="#e8e8e8")

titolo = tk.Label(
    finestra,
    text="GESTIONE CONCESSIONARIA",
    font=("Arial", 18, "bold"),
    bg="#e8e8e8",
    fg="#1c3d5a"
)

titolo.pack(pady=25)

descrizione = tk.Label(
    finestra,
    text="Generazione automatica dei report delle automobili",
    font=("Arial", 11),
    bg="#e8e8e8"
)

descrizione.pack(pady=10)

pulsante = tk.Button(
    finestra,
    text="CARICA FILE JSON",
    font=("Arial", 12, "bold"),
    bg="#2874a6",
    fg="white",
    width=25,
    height=2,
    command=seleziona_file
)

pulsante.pack(pady=25)

etichetta_test_drive = tk.Label(
    finestra,
    text="Automobili impegnate in un test drive: 0",
    font=("Arial", 11, "bold"),
    bg="#e8e8e8",
    fg="#218838"
)

etichetta_test_drive.pack(pady=20)

aggiorna_test_drive()

finestra.mainloop()

