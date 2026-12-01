# Test 9: Abgeleitete UML-Attribute (/erreichte_ects, /notendurchschnitt) per @property.
# Werte werden dynamisch berechnet statt gespeichert; ohne Noten ist der Schnitt None (Feedback 4).
# Ergebnis: Werte sind immer aktuell, nur lesbar und vor direktem Überschreiben geschützt.


# 1. Die Klassen
class Modul:
    def __init__(self, titel, ects):
        self.titel = titel
        self.ects = ects


class Modulbelegung:
    def __init__(self, modul, status="OFFEN", note=None):
        self.modul = modul
        self.status = status
        self.note = note


class Student:
    def __init__(self, name):
        self.name = name
        self.belegungen = []

    @property
    def erreichte_ects(self):               # Summe der bestandenen ECTS
        summe = 0
        for b in self.belegungen:
            if b.status == "BESTANDEN":
                summe = summe + b.modul.ects
        return summe

    @property
    def notendurchschnitt(self):            # nach ECTS gewichtet
        summe_gewichtet = 0
        summe_ects = 0
        for b in self.belegungen:
            if b.status == "BESTANDEN" and b.note is not None:
                summe_gewichtet = summe_gewichtet + b.note * b.modul.ects
                summe_ects = summe_ects + b.modul.ects
        if summe_ects == 0:
            return None                     # noch kein Schnitt möglich
        return round(summe_gewichtet / summe_ects, 2)


jordan = Student("Jordan")

# 2. Noch nichts bestanden
print("Start:     ", jordan.erreichte_ects, "ECTS, Schnitt:", jordan.notendurchschnitt)

# 3. Bestanden ohne Note: ECTS zählen, Schnitt bleibt None
jordan.belegungen.append(Modulbelegung(Modul("Projekt ohne Note", 5), "BESTANDEN"))
print("Ohne Note: ", jordan.erreichte_ects, "ECTS, Schnitt:", jordan.notendurchschnitt)

# 4. Mit Noten: gewichteter Schnitt
jordan.belegungen.append(Modulbelegung(Modul("Artificial Intelligence", 5), "BESTANDEN", 1.0))
jordan.belegungen.append(Modulbelegung(Modul("Bachelorarbeit", 10), "BESTANDEN", 2.0))
print("Mit Noten: ", jordan.erreichte_ects, "ECTS, Schnitt:", jordan.notendurchschnitt)

# 5. Berechnete Werte kann man nicht setzen
try:
    jordan.notendurchschnitt = 1.0
except AttributeError:
    print("Abgelehnt:  notendurchschnitt wird berechnet, nicht gesetzt")