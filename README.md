# Studien-Dashboard

Prototyp „Dashboard für mein Studium“ im Modul DLBDSOOFPP01_D.

Das Dashboard überwacht drei Ziele: 
- Notendurchschnitt ≤ 2,0
- Abschluss
in der Regelstudienzeit (36 Monate)
- Tempo von 5 ECTS pro Monat.

## Voraussetzungen und Start
- Python 3.10 oder neuer, nur Standardbibliothek (keine Installation nötig)
- Start aus dem Projektordner:
  ```
  python Phase3/app.py
  ```

## Bedienung
- Oben: Notendurchschnitt, Fortschrittskreis (ECTS) und Zeitplan
- Unten: Modultabelle mit einem Reiter je Semester
- Modul markieren und „Modul bearbeiten“ klicken oder doppelklicken,
  dann Status und Note ändern; Änderungen werden automatisch gespeichert
- Eine Note gibt es nur bei „bestanden“: Beim Wechsel auf „offen“ oder
  „eingebucht“ zuerst das Notenfeld leeren, sonst wird die Eingabe abgelehnt

## Daten
- `Phase3/daten/startdaten.json`: „Studienplan-Basis“ - Studienablaufplan (33 Module, 180 ECTS), keine Änderung
- `Phase3/daten/fortschritt.json`:  „Mein Fortschritt“ - entsteht beim ersten Speichern
- Wahlmodul eintragen: Titel und Prüfungsform in der JSON-Datei ändern
  (in `fortschritt.json`, sobald sie existiert)
- Von vorn beginnen: `fortschritt.json` löschen

## Projektstruktur
```
Phase1/   Machbarkeitstests (test1–4)
Phase2/   Tests zu den OOP-Konzepten (test5–9), Gesamtarchitektur.svg
Phase3/   Prototyp
  domain/      Fachklassen und Enums
  repository/  Laden und Speichern (JSON)
  service/     Berechnungen
  controller/  Vermittler und DTOs
  view/        Oberfläche (tkinter)
  daten/       Startdaten
  app.py       Startpunkt
  UML_Finalisierungsphase.svg
```

## Tests
Je ein Test pro Schicht, Start aus dem Ordner `Phase3`:
```
python test_domain.py
python test_repository.py
python test_service.py
python test_controller.py
```

## Dokumentation


- Ein Commit pro Klasse bzw. Datei, Schicht für Schicht
  (Domain → Repository → Service → Controller → View → App)
- Am Ende jeder Schicht ein eigener Commit für deren Test
- Docstrings: Klasse und Methode mit Logik in jeder Datei.
- Kommentare: Eingesetzt, wo sie das Warum? erklären.

