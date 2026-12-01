# Test 7: Vererbung und abstrakte Klassen (altes Phase-1-Modell).
# Ergebnis: Funktioniert, ist hier aber unnötig komplex -> Enum reicht (Feedback 1).

from abc import ABC, abstractmethod


# 1. Abstrakte Oberklasse
class Pruefungsleistung(ABC):
    @abstractmethod
    def beschreibung(self):
        pass


# 2. Unterklassen
class Klausur(Pruefungsleistung):
    def beschreibung(self):
        return "Schriftliche Prüfung vor Ort oder online"


class SchriftlicheArbeit(Pruefungsleistung):
    def beschreibung(self):
        return "Schriftliche Ausarbeitung, z. B. Hausarbeit oder Fallstudie"


# 3. Unterklassen testen
klausur = Klausur()
arbeit = SchriftlicheArbeit()

print("Klausur:", klausur.beschreibung())
print("Arbeit: ", arbeit.beschreibung())


# 4. Abstrakte Klasse direkt erstellen geht nicht
try:
    Pruefungsleistung()
except TypeError as fehler:
    print("Abgelehnt:", fehler)

