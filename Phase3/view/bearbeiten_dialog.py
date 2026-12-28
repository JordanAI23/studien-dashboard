"""View-Schicht: Dialog zum Bearbeiten von Status und Note."""

import tkinter as tk
from tkinter import ttk

from domain.enums import Status

SCHRIFT = "Segoe UI"


class BearbeitenDialog(tk.Toplevel):
    """Popup zum Ändern von Status und Note eines Moduls."""

    def __init__(self, fenster, controller, modul_titel, status, note):
        super().__init__(fenster)
        self._controller = controller
        self._modul_titel = modul_titel
        self._status = status
        self._note = note

        self.title("Modul bearbeiten")
        self.resizable(False, False)
        # Modal: Hauptfenster ist gesperrt, solange der Dialog offen ist
        self.transient(fenster)
        self.grab_set()

        self._baue_gui()

    def _baue_gui(self):
        """Titel, Statusliste, Notenfeld, Fehlerzeile und zwei Knöpfe."""
        rand = {"padx": 20}

        tk.Label(self, text=self._modul_titel,
                 font=(SCHRIFT, 12, "bold")).pack(pady=(15, 10), **rand)

        # Status als Auswahlliste aus dem Enum (keine Tippfehler möglich)
        tk.Label(self, text="Status:", font=(SCHRIFT, 10)).pack(
            anchor="w", **rand)
        self._status_wahl = tk.StringVar(value=self._status.value)
        werte = []
        for status in Status:
            werte.append(status.value)
        ttk.Combobox(self, textvariable=self._status_wahl, values=werte,
                     state="readonly").pack(fill="x", pady=(0, 10), **rand)

        # Note als Text; Anzeige mit Komma wie im Dashboard
        tk.Label(self, text="Note (nur bei bestanden, z. B. 1,7):",
                 font=(SCHRIFT, 10)).pack(anchor="w", **rand)
        vorbelegung = ""
        if self._note is not None:
            vorbelegung = str(self._note).replace(".", ",")
        self._note_eingabe = tk.StringVar(value=vorbelegung)
        ttk.Entry(self, textvariable=self._note_eingabe).pack(
            fill="x", pady=(0, 10), **rand)

        self._lbl_fehler = tk.Label(self, text="", fg="#c2410c",
                                    wraplength=260, font=(SCHRIFT, 9))
        self._lbl_fehler.pack(pady=(0, 10), **rand)

        knoepfe = tk.Frame(self)
        knoepfe.pack(pady=(0, 15))
        ttk.Button(knoepfe, text="Übernehmen",
                   command=self.uebernehmen).pack(side="left", padx=5)
        ttk.Button(knoepfe, text="Abbrechen",
                   command=self.destroy).pack(side="left", padx=5)

    def uebernehmen(self):
        """Wandelt die Eingaben um und gibt sie an den Controller weiter.

        Leeres Notenfeld -> None, "1,7" -> 1.7. Ungültige Eingaben
        (ValueError) werden im Dialog angezeigt, der Dialog bleibt offen.
        """
        neuer_status = Status(self._status_wahl.get())
        text = self._note_eingabe.get().strip()

        try:
            if text == "":
                neue_note = None
            else:
                try:
                    neue_note = float(text.replace(",", "."))
                except ValueError:
                    raise ValueError("Die Note muss eine Zahl sein, "
                                     "z. B. 1,7.")
            self._controller.bearbeite_modul(self._modul_titel,
                                             neuer_status, neue_note)
            self.destroy()  # nur schließen, wenn alles gültig war
        except ValueError as fehler:
            self._lbl_fehler.config(text=str(fehler))
