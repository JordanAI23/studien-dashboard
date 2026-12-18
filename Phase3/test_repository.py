"""Test der Repository-Schicht.

Prüft je Klasse das Kernverhalten:
1. StudentRepository: abstrakt, direkt erzeugen nicht möglich (TypeError)
2. JsonStudentRepository: lade() ohne Datei gibt None, mit Startdaten Student
3. speichere(): Änderungen bleiben nach erneutem Laden erhalten
"""

import os

from domain.enums import Status
from repository.json_student_repository import JsonStudentRepository
from repository.student_repository import StudentRepository

# 1. StudentRepository
print("\n--- 1. StudentRepository ---")
try:
    StudentRepository()
except TypeError:
    print("Abgelehnt: abstrakte Klasse kann man nicht erzeugen")

# 2. JsonStudentRepository: lade()
print("\n--- 2. lade() ---")
leer = JsonStudentRepository("gibt_es_nicht.json")
print("Ohne Datei:", leer.lade())

start = JsonStudentRepository("daten/startdaten.json")
jordan = start.lade()
print(jordan.name, "-", jordan.studiengang.bezeichnung)
print("Semester:", len(jordan.studiengang.semester))
print("Belegungen:", len(jordan.belegungen))

# 3. speichere() und wieder laden
print("\n--- 3. speichere() ---")
erste = jordan.belegungen[0]
erste.bearbeiten(Status.BESTANDEN, 1.7)

test = JsonStudentRepository("test.json")
test.speichere(jordan)
geladen = test.lade()
wieder = geladen.belegungen[0]
print("Nach Laden:", wieder.modul.titel, wieder.status.name, wieder.note)

os.remove("test.json")
print("Testdatei gelöscht")
