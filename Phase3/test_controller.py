"""Test der Controller-Schicht.

Prüft das Zusammenspiel von Repository, Service, DTOs und Domain:
1. lade_dashboard_daten(): DashboardDaten mit Kennzahlen und 33 Modulzeilen
2. bearbeite_modul(): gültige Eingabe ändert Note, Schnitt und ECTS
3. Ungültige Eingaben: ValueError, es wird nichts gespeichert
"""

import os

from controller.dashboard_controller import DashboardController
from domain.enums import Status
from repository.json_student_repository import JsonStudentRepository
from service.fortschritt_service import FortschrittService

jordan = JsonStudentRepository("daten/startdaten.json").lade()
test_repo = JsonStudentRepository("test.json")
controller = DashboardController(jordan, test_repo, FortschrittService())

# 1. lade_dashboard_daten()
print("\n--- 1. lade_dashboard_daten() ---")
daten = controller.lade_dashboard_daten()
print(type(daten).__name__)
print("Durchschnitt:", daten.notendurchschnitt, "| Ziel:", daten.zielnote)
print("ECTS:", daten.erreichte_ects, "von", daten.gesamt_ects)
print("Modulzeilen:", len(daten.module))

# 2. bearbeite_modul() mit gültigen Werten
print("\n--- 2. bearbeite_modul() ---")
controller.bearbeite_modul("Artificial Intelligence", Status.BESTANDEN, 1.7)
daten = controller.lade_dashboard_daten()
erste = daten.module[0]
print(erste.titel, erste.status.name, erste.note)
print("Durchschnitt:", daten.notendurchschnitt,
      "| ECTS:", daten.erreichte_ects)
print("Gespeichert:", os.path.exists("test.json"))

# 3. Ungültige Eingaben
print("\n--- 3. Ungültige Eingaben ---")
try:
    controller.bearbeite_modul("Gibt es nicht", Status.OFFEN)
except ValueError as fehler:
    print("Abgelehnt:", fehler)

try:
    controller.bearbeite_modul("Artificial Intelligence",
                               Status.BESTANDEN, 5.0)
except ValueError as fehler:
    print("Abgelehnt:", fehler)

gespeichert = test_repo.lade().belegungen[0]
print("In Datei unverändert:", gespeichert.status.name, gespeichert.note)

os.remove("test.json")
print("Testdatei gelöscht")
