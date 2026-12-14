"""Test der Entity-Klassen der Domain-Schicht.

Prüft je Klasse das Kernverhalte:
1. Modul: Werte lesen, Schreibschutz (AttributeError)
2. Modulbelegung: bearbeiten() übernimmt gültige, lehnt ungültige Eingaben ab
3. Semester: Aggregation, summe_ects wird berechnet
4. Studiengang: Komposition, Semester aus dem Zeitmodell
5. Student: Komposition, belege() erzeugt eine neue Belegung
"""


from datetime import date

from domain.enums import Abschluss, Pruefungsform, Status, Zeitmodell
from domain.modul import Modul
from domain.modulbelegung import Modulbelegung
from domain.semester import Semester
from domain.studiengang import Studiengang
from domain.student import Student

# 1. Modul
print("\n--- 1. Modul ---")
mathe = Modul("Mathematik: Analysis", 5, Pruefungsform.KLAUSUR)
print(mathe.titel, mathe.ects, mathe.pruefungsform.value)

try:
    mathe.ects = 10
except AttributeError:
    print("Abgelehnt: ects kann man nur lesen")

# 2. Modulbelegung
print("\n--- 2. Modulbelegung ---")
belegung = Modulbelegung(mathe)
print("Start:", belegung.status.name, belegung.note)

belegung.bearbeiten(Status.BESTANDEN, 1.7)
print("Gültig:", belegung.status.name, belegung.note)

try:
    belegung.bearbeiten(Status.EINGEBUCHT, 2.0)
except ValueError as fehler:
    print("Abgelehnt:", fehler)

try:
    belegung.bearbeiten(Status.BESTANDEN, 5.0)
except ValueError as fehler:
    print("Abgelehnt:", fehler)

print("Unverändert:", belegung.status.name, belegung.note)

# 3. Semester
print("\n--- 3. Semester ---")
s1 = Semester(1)
python_modul = Modul("Einführung in die Programmierung mit Python", 5,
                     Pruefungsform.KLAUSUR)
s1.fuege_modul_hinzu(mathe)
s1.fuege_modul_hinzu(python_modul)
print("Semester", s1.nummer, "->", s1.summe_ects, "ECTS")

# 4. Studiengang
print("\n--- 4. Studiengang ---")
ki = Studiengang("Angewandte Künstliche Intelligenz", Abschluss.BACHELOR,
                 Zeitmodell.VOLLZEIT, 180)
print(ki.bezeichnung, ki.abschluss.value, ki.gesamt_ects, "ECTS")
print("Regelstudienzeit:", ki.regelstudienzeit_monate, "Monate")
print("Semester:", len(ki.semester))

# 5. Student
print("\n--- 5. Student ---")
jordan = Student("Jordan", date(2026, 7, 31), 2.0, ki)
jordan.belege(mathe)
print(jordan.name, "studiert", jordan.studiengang.bezeichnung)
print("Belegungen:", len(jordan.belegungen))
erste = jordan.belegungen[0]
print(erste.modul.titel, erste.status.name, erste.note)

