"""Test der Service-Schicht.

Prüft die Berechnungen des FortschrittService mit den Startdaten:
1. Start: noch nichts bestanden, Notendurchschnitt None
2. Nach Noten: ECTS und gewichteter Schnitt (ohne Note zählt nur bei ECTS)
3. Zeitplan: Enddatum, Restmonate, Soll-ECTS, im Zeitplan
4. Grenzfälle: nach dem Ende und vor dem Start
"""

from datetime import date

from domain.enums import Status
from repository.json_student_repository import JsonStudentRepository
from service.fortschritt_service import FortschrittService

jordan = JsonStudentRepository("daten/startdaten.json").lade()
service = FortschrittService()
stichtag = date(2026, 12, 18)

# 1. Start
print("\n--- 1. Start ---")
print("Erreichte ECTS:", service.berechne_erreichte_ects(jordan))
print("Notendurchschnitt:", service.berechne_notendurchschnitt(jordan))

# 2. Nach Noten
print("\n--- 2. Nach Noten ---")
jordan.belegungen[0].bearbeiten(Status.BESTANDEN, 1.7)
jordan.belegungen[1].bearbeiten(Status.BESTANDEN, 2.3)
jordan.belegungen[2].bearbeiten(Status.BESTANDEN)
print("Erreichte ECTS:", service.berechne_erreichte_ects(jordan))
print("Notendurchschnitt:", service.berechne_notendurchschnitt(jordan))

# 3. Zeitplan
print("\n--- 3. Zeitplan am", stichtag, "---")
print("Enddatum:", service.berechne_enddatum(jordan))
print("Restmonate:", service.berechne_restmonate(jordan, stichtag))
print("Soll-ECTS:", service.berechne_soll_ects(jordan, stichtag))
print("Im Zeitplan:", service.ist_im_zeitplan(jordan, stichtag))

# 4. Grenzfälle
print("\n--- 4. Grenzfälle ---")
nach_ende = date(2030, 1, 1)
vor_start = date(2026, 5, 1)
print("Nach dem Ende: Restmonate",
      service.berechne_restmonate(jordan, nach_ende),
      "| Soll", service.berechne_soll_ects(jordan, nach_ende))
print("Vor dem Start: Soll", service.berechne_soll_ects(jordan, vor_start))
