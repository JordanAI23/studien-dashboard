# Test 8: Prüft, wie Komposition, Aggregation und Assoziation in Python aussehen.
# Student erzeugt seine Belegungen selbst (Komposition), Semester bekommt
# fertige Module (Aggregation), Belegung kennt ihr Modul (Assoziation).
# Ergebnis: Alles sind Verweise, der Unterschied ist nur, wer das Objekt erzeugt.


# 1. Die Klassen
class Modul:
    def __init__(self, titel, ects):
        self.titel = titel
        self.ects = ects


class Semester:
    def __init__(self, nummer):
        self.nummer = nummer
        self.module = []                    # 1..* = Liste

    def fuege_modul_hinzu(self, modul):     # Aggregation: kommt von außen
        self.module.append(modul)


class Modulbelegung:
    def __init__(self, modul):
        self.modul = modul                  # Assoziation: kennt das Modul
        self.status = "OFFEN"


class Student:
    def __init__(self, name):
        self.name = name
        self.belegungen = []                # 1..* = Liste

    def belege(self, modul):                # Komposition: erzeugt selbst
        belegung = Modulbelegung(modul)
        self.belegungen.append(belegung)


# 2. Module gibt es unabhängig
mathe = Modul("Mathematik: Analysis", 5)
ki = Modul("Artificial Intelligence", 5)

# 3. Aggregation: Semester bekommt die Module
semester1 = Semester(1)
semester1.fuege_modul_hinzu(mathe)
semester1.fuege_modul_hinzu(ki)

# 4. Komposition: Student erzeugt seine Belegungen
jordan = Student("Jordan")
jordan.belege(mathe)
jordan.belege(ki)

for belegung in jordan.belegungen:
    print(belegung.modul.titel, "->", belegung.status)

# 5. Dasselbe Modul im Semester und in der Belegung?
print("Gleiches Objekt:", semester1.module[0] is jordan.belegungen[0].modul)
