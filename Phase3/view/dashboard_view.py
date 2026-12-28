"""View-Schicht: Hauptfenster des Studien-Dashboards."""

import tkinter as tk
from tkinter import ttk

from domain.enums import Status
from view.bearbeiten_dialog import BearbeitenDialog

# Farben und Schriften an einer Stelle (kurze Zeilen, einheitliche Optik)
HINTERGRUND = "#f5f5f4"
KARTE = "#ffffff"
RAHMEN = "#e5e7eb"
OFFEN = "#d1d5db"
TEXT = "#111827"
GRAU = "#6b7280"
GRUEN = "#15803d"
GRUEN_DUNKEL = "#166534"
GELB = "#f59e0b"
GELB_TEXT = "#b45309"
ORANGE = "#c2410c"
ORANGE_DUNKEL = "#9a3412"
HELL = "#ffedd5"

SCHRIFT = "Segoe UI"
TITEL_KLEIN = (SCHRIFT, 9, "bold")
NORMAL = (SCHRIFT, 10)
KLEIN = (SCHRIFT, 9)


def als_note(wert):
    """Formatiert eine Note mit Komma, z. B. 1.7 -> '1,7'; None -> '–'."""
    if wert is None:
        return "–"
    return f"{wert:.1f}".replace(".", ",")


class DashboardView(tk.Tk):
    """Hauptfenster: Notenkasten, Fortschrittskreis, Zeit-Kasten, Tabelle."""

    def __init__(self, controller):
        super().__init__()
        self._controller = controller
        self._daten = None
        self.title("Studien-Dashboard")
        self.geometry("920x760")
        self.configure(bg=HINTERGRUND)

        self._style_einrichten()
        self._baue_layout()

    # --- Aufbau ---

    def _style_einrichten(self):
        """Schriften und Farben der Tabelle."""
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("Treeview", rowheight=32, font=NORMAL,
                        background=KARTE, fieldbackground=KARTE,
                        borderwidth=0)
        style.configure("Treeview.Heading", font=TITEL_KLEIN,
                        foreground=GRAU, background=KARTE)

    def _neue_karte(self, eltern, spalte, abstand):
        """Weiße Karte mit grauem Rahmen in einer Spalte der Kartenreihe."""
        karte = tk.Frame(eltern, bg=KARTE, padx=18, pady=16,
                         highlightbackground=RAHMEN, highlightthickness=1)
        karte.grid(row=0, column=spalte, sticky="nsew", padx=abstand)
        return karte

    def _baue_layout(self):
        """Ordnet Überschrift, drei Karten und die Modultabelle an."""
        container = tk.Frame(self, bg=HINTERGRUND, padx=28, pady=24)
        container.pack(fill="both", expand=True)

        self._lbl_gruss = tk.Label(container, text="Hi!",
                                   font=(SCHRIFT, 20, "bold"),
                                   bg=HINTERGRUND, fg=TEXT)
        self._lbl_gruss.pack(anchor="w")
        self._lbl_studiengang = tk.Label(container, text="", font=NORMAL,
                                         bg=HINTERGRUND, fg=GRAU)
        self._lbl_studiengang.pack(anchor="w", pady=(2, 18))

        karten = tk.Frame(container, bg=HINTERGRUND)
        karten.pack(fill="x", pady=(0, 18))
        karten.columnconfigure((0, 1, 2), weight=1, uniform="karten")

        self._baue_notenkasten(karten)
        self._baue_fortschritt(karten)
        self._baue_zeitkasten(karten)
        self._baue_tabelle(container)

    def _baue_notenkasten(self, karten):
        """Karte 1: Notendurchschnitt im Vergleich zur Zielnote."""
        karte = self._neue_karte(karten, 0, (0, 10))
        tk.Label(karte, text="NOTENDURCHSCHNITT", font=TITEL_KLEIN,
                 bg=KARTE, fg=GRAU).pack(anchor="w")

        zeile = tk.Frame(karte, bg=KARTE)
        zeile.pack(anchor="w", pady=(10, 6))
        self._lbl_note = tk.Label(zeile, text="–",
                                  font=(SCHRIFT, 30, "bold"),
                                  bg=KARTE, fg=GRUEN)
        self._lbl_note.pack(side="left")
        self._lbl_ziel = tk.Label(zeile, text="Ziel ≤ –", font=NORMAL,
                                  bg=KARTE, fg=GRAU)
        self._lbl_ziel.pack(side="left", padx=(8, 0), pady=(12, 0))

        self._lbl_noten_info = tk.Label(karte, text="", font=KLEIN,
                                        bg=KARTE, fg=GRAU)
        self._lbl_noten_info.pack(anchor="w", pady=(8, 0))

    def _baue_fortschritt(self, karten):
        """Karte 2: Fortschrittskreis (Idee aus Machbarkeitstest 4)."""
        karte = self._neue_karte(karten, 1, 5)
        self._lbl_fortschritt = tk.Label(karte, text="FORTSCHRITT",
                                         font=TITEL_KLEIN, bg=KARTE, fg=GRAU)
        self._lbl_fortschritt.pack(anchor="w")

        self._canvas = tk.Canvas(karte, width=150, height=150, bg=KARTE,
                                 highlightthickness=0)
        self._canvas.pack(pady=(6, 4))
        legende = tk.Frame(karte, bg=KARTE)
        legende.pack()
        for farbe, text in ((GRUEN, "bestanden"), (GELB, "eingebucht"),
                            (OFFEN, "offen")):
            tk.Label(legende, text="●", font=(SCHRIFT, 9), bg=KARTE,
                     fg=farbe).pack(side="left")
            tk.Label(legende, text=text + "  ", font=(SCHRIFT, 8),
                     bg=KARTE, fg=GRAU).pack(side="left")

    def _baue_zeitkasten(self, karten):
        """Karte 3: Restmonate und Ist/Soll; Farbe zeigt den Zeitplan."""
        self._zeitkarte = tk.Frame(karten, bg=ORANGE, padx=18, pady=16)
        self._zeitkarte.grid(row=0, column=2, sticky="nsew", padx=(10, 0))

        self._lbl_zeit_titel = tk.Label(self._zeitkarte, text="ZEIT & TEMPO",
                                        font=TITEL_KLEIN, bg=ORANGE, fg=HELL)
        self._lbl_zeit_titel.pack(anchor="w")

        self._zeit_zeile = tk.Frame(self._zeitkarte, bg=ORANGE)
        self._zeit_zeile.pack(anchor="w", pady=(6, 0))
        self._lbl_monate = tk.Label(self._zeit_zeile, text="–",
                                    font=(SCHRIFT, 28, "bold"),
                                    bg=ORANGE, fg=KARTE)
        self._lbl_monate.pack(side="left")
        self._lbl_monate_text = tk.Label(self._zeit_zeile,
                                         text="Monate übrig", font=NORMAL,
                                         bg=ORANGE, fg=HELL)
        self._lbl_monate_text.pack(side="left", padx=(6, 0), pady=(10, 0))

        self._lbl_enddatum = tk.Label(self._zeitkarte, text="bis –",
                                      font=KLEIN, bg=ORANGE, fg=HELL)
        self._lbl_enddatum.pack(anchor="w", pady=(0, 8))

        self._zeit_unten = tk.Frame(self._zeitkarte, bg=ORANGE_DUNKEL,
                                    padx=10, pady=8)
        self._zeit_unten.pack(fill="x")
        self._lbl_ist_soll = tk.Label(self._zeit_unten, text="",
                                      font=(SCHRIFT, 10, "bold"),
                                      bg=ORANGE_DUNKEL, fg=KARTE)
        self._lbl_ist_soll.pack(anchor="w")
        self._lbl_tempo = tk.Label(self._zeit_unten, text="",
                                   font=(SCHRIFT, 8),
                                   bg=ORANGE_DUNKEL, fg=HELL)
        self._lbl_tempo.pack(anchor="w")

    def _baue_tabelle(self, container):
        """Modultabelle mit Knopf; Knopf oder Doppelklick öffnet Dialog."""
        karte = tk.Frame(container, bg=KARTE, padx=18, pady=16,
                         highlightbackground=RAHMEN, highlightthickness=1)
        karte.pack(fill="both", expand=True)

        kopf = tk.Frame(karte, bg=KARTE)
        kopf.pack(fill="x", pady=(0, 10))
        tk.Label(kopf, text="Module", font=(SCHRIFT, 13, "bold"),
                 bg=KARTE, fg=TEXT).pack(side="left")
        ttk.Button(kopf, text="Modul bearbeiten",
                   command=self._auswahl_bearbeiten).pack(side="right")

        # Reiter je Semester (Konzept Phase 1): zeigt nur dessen Module
        reiter = tk.Frame(karte, bg=KARTE)
        reiter.pack(fill="x", pady=(0, 8))
        self._semester = tk.IntVar(value=1)
        for nummer in range(1, 7):
            ttk.Radiobutton(reiter, text=f"Semester {nummer}",
                            variable=self._semester, value=nummer,
                            style="Toolbutton",
                            command=self._fuelle_tabelle).pack(
                side="left", padx=(0, 4))

        spalten = ("titel", "ects", "status", "note")
        self._tabelle = ttk.Treeview(karte, columns=spalten,
                                     show="headings", height=6)
        self._tabelle.heading("titel", text="MODUL", anchor="w")
        self._tabelle.heading("ects", text="ECTS")
        self._tabelle.heading("status", text="STATUS")
        self._tabelle.heading("note", text="NOTE")
        self._tabelle.column("titel", width=480, anchor="w")
        self._tabelle.column("ects", width=80, anchor="center")
        self._tabelle.column("status", width=130, anchor="center")
        self._tabelle.column("note", width=80, anchor="center")
        self._tabelle.pack(fill="both", expand=True)
        # Statusfarbe je Zeile (wie die Farben im Kreis)
        self._tabelle.tag_configure("bestanden", foreground=GRUEN)
        self._tabelle.tag_configure("eingebucht", foreground=GELB_TEXT)
        self._tabelle.tag_configure("offen", foreground=TEXT)

        self._lbl_fuss = tk.Label(karte, text="", font=KLEIN,
                                  bg=KARTE, fg=GRAU)
        self._lbl_fuss.pack(anchor="w", pady=(10, 0))

        self._tabelle.bind("<Double-1>",
                           lambda ereignis: self._auswahl_bearbeiten())

    # --- Anzeigen ---

    def zeige(self, daten):
        """Füllt alle Bereiche mit den Werten aus dem DashboardDaten-DTO."""
        self._daten = daten
        ende = daten.enddatum.strftime("%d.%m.%Y")

        # 0. Kopfzeile: Vorname und Studiengang
        vorname = daten.name.split()[0]
        self._lbl_gruss.config(text=f"Hi {vorname}! :)")
        self._lbl_studiengang.config(text=daten.studiengang)

        # 1. Notenkasten (None = noch keine Note -> grau und '–')
        schnitt = daten.notendurchschnitt
        if schnitt is None:
            farbe, info = GRAU, "Noch keine Noten"
        elif schnitt <= daten.zielnote:
            farbe, info = GRUEN, "Ziel erreicht"
        else:
            farbe, info = ORANGE, "Über der Zielnote"
        self._lbl_note.config(text=als_note(schnitt), fg=farbe)
        self._lbl_ziel.config(text="Ziel ≤ " + als_note(daten.zielnote))
        self._lbl_noten_info.config(text=info + " · ECTS-gewichtet")

        # 2. Fortschrittskreis
        self._lbl_fortschritt.config(text="FORTSCHRITT BIS " + ende)
        self._zeichne_kreis(daten)

        # 3. Zeit-Kasten: grün im Zeitplan, orange bei Rückstand
        if daten.im_zeitplan:
            oben, unten, tempo = GRUEN, GRUEN_DUNKEL, "Im Zeitplan"
        else:
            fehlen = daten.soll_ects - daten.erreichte_ects
            oben, unten = ORANGE, ORANGE_DUNKEL
            tempo = f"Hinter dem Plan: {fehlen} ECTS fehlen"
        for teil in (self._zeitkarte, self._lbl_zeit_titel,
                     self._zeit_zeile, self._lbl_monate,
                     self._lbl_monate_text, self._lbl_enddatum):
            teil.config(bg=oben)
        for teil in (self._zeit_unten, self._lbl_ist_soll, self._lbl_tempo):
            teil.config(bg=unten)
        self._lbl_monate.config(text=str(daten.restmonate))
        self._lbl_enddatum.config(text="bis " + ende)
        self._lbl_ist_soll.config(text=f"Ist: {daten.erreichte_ects} ECTS"
                                       f"   |   Soll: {daten.soll_ects} ECTS")
        self._lbl_tempo.config(text=tempo)

        # 4. Tabelle für den gewählten Reiter
        self._fuelle_tabelle()

    def _fuelle_tabelle(self):
        """Zeigt nur die Module des gewählten Semester-Reiters."""
        self._tabelle.delete(*self._tabelle.get_children())
        if self._daten is None:
            return
        gewaehlt = self._semester.get()
        summe_ects = 0
        anzahl = 0
        # iid = Position in daten.module, damit die Auswahl die Zeile findet
        for position, zeile in enumerate(self._daten.module):
            if zeile.semester == gewaehlt:
                self._tabelle.insert("", "end", iid=str(position), values=(
                    zeile.titel, zeile.ects, zeile.status.value,
                    als_note(zeile.note)), tags=(zeile.status.value,))
                summe_ects += zeile.ects
                anzahl += 1
        self._lbl_fuss.config(text=f"Semester {gewaehlt} · {summe_ects} ECTS"
                                   f" · {anzahl} Module")

    def _zeichne_kreis(self, daten):
        """Ring aus Modulstücken nach ECTS, sechs Segmente je Semester.

        Grün = bestanden, gelb = eingebucht, grau = offen.
        Ein Modul mit 5 ECTS ist bei 180 ECTS genau 10 Grad groß.
        """
        self._canvas.delete("all")
        gesamt = daten.gesamt_ects
        if gesamt <= 0:
            return
        rahmen = (6, 6, 144, 144)
        farben = {Status.BESTANDEN: GRUEN, Status.EINGEBUCHT: GELB,
                  Status.OFFEN: OFFEN}

        # Modulstücke im Uhrzeigersinn ab 12 Uhr (90 Grad)
        winkel = 90
        for zeile in daten.module:
            groesse = zeile.ects / gesamt * 360
            self._canvas.create_arc(rahmen, start=winkel, extent=-groesse,
                                    fill=farben[zeile.status],
                                    outline=KARTE, width=1)
            winkel -= groesse

        # breite weiße Trennlinien zwischen den sechs Semestern
        winkel = 90
        for nummer in range(1, 7):
            summe = 0
            for zeile in daten.module:
                if zeile.semester == nummer:
                    summe += zeile.ects
            groesse = summe / gesamt * 360
            self._canvas.create_arc(rahmen, start=winkel, extent=-groesse,
                                    outline=KARTE, width=5)
            winkel -= groesse

        # weißer Innenkreis -> Ring, Zahl in der Mitte
        self._canvas.create_oval((42, 42, 108, 108), fill=KARTE, outline="")
        self._canvas.create_text(75, 68, text=str(daten.erreichte_ects),
                                 font=(SCHRIFT, 13, "bold"), fill=TEXT)
        self._canvas.create_text(75, 85, text=f"von {gesamt} ECTS",
                                 font=(SCHRIFT, 7), fill=GRAU)

    # --- Bearbeiten ---

    def _auswahl_bearbeiten(self):
        """Holt die markierte Zeile und übergibt Titel, Status und Note."""
        auswahl = self._tabelle.selection()
        if not auswahl:
            return
        zeile = self._daten.module[int(auswahl[0])]
        self.oeffne_bearbeiten(zeile.titel, zeile.status, zeile.note)

    def oeffne_bearbeiten(self, modul_titel, status, note):
        """Öffnet den Dialog; danach werden die Daten neu angezeigt."""
        dialog = BearbeitenDialog(self, self._controller,
                                  modul_titel, status, note)
        self.wait_window(dialog)
        self.zeige(self._controller.lade_dashboard_daten())
