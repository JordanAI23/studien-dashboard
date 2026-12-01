# Test 6: Feste Auswahllisten mit Enums für Prüfungsform (Feedback 1),
# Abschluss (Feedback 5), Status und Zeitmodell.
# Ergebnis: Nur definierte Werte sind erlaubt, falsche werden abgelehnt.


from enum import Enum                   # feste Auswahlwerte


# 1. Enums
class Status(Enum):
    OFFEN = "offen"
    EINGEBUCHT = "eingebucht"
    BESTANDEN = "bestanden"


class Zeitmodell(Enum):
    VOLLZEIT = 36                       # Wert = Monate Regelstudienzeit
    TEILZEIT_I = 48
    TEILZEIT_II = 72


class Pruefungsform(Enum):
    KLAUSUR = "Klausur"
    ADVANCED_WORKBOOK = "Advanced Workbook"
    PORTFOLIO = "Portfolio"
    PROJEKTBERICHT = "Projektbericht"
    FALLSTUDIE = "Fallstudie"
    FACHPRAESENTATION = "Fachpräsentation"
    SEMINARARBEIT = "Seminararbeit"


class Abschluss(Enum):
    BACHELOR = "Bachelor"
    MASTER = "Master"


# 2. Ein Modul merkt sich seine Prüfungsform
class Modul:
    def __init__(self, titel, ects, pruefungsform):
        self.titel = titel
        self.ects = ects
        self.pruefungsform = pruefungsform   # nur merken, nichts erzeugen


mathe = Modul("Mathematik: Analysis", 5, Pruefungsform.KLAUSUR)
projekt = Modul("Projekt: OOP mit Python", 5, Pruefungsform.PORTFOLIO)

print(mathe.titel, "->", mathe.pruefungsform.value)
print(projekt.titel, "->", projekt.pruefungsform.value)

# 3. Die anderen Enums ausprobieren
print("Abschluss:", Abschluss.BACHELOR.value)
print("Vollzeit:", Zeitmodell.VOLLZEIT.value, "Monate")
print("Start-Status:", Status.OFFEN.name)

# 4. Alle Prüfungsformen anzeigen
for form in Pruefungsform:
    print("-", form.value)

# 5. Falscher Wert Test
try:
    Pruefungsform("Tanzprüfung")
except ValueError as fehler:
    print("Abgelehnt:", fehler)
