# Test 5: Kapselung von Modulbelegung (_status, _note) und optionale Note (Feedback 3).
# Zugriff nur lesend per @property, Änderungen nur validiert über bearbeiten().
# Ergebnis: Gültige Werte werden übernommen, ungültige und direkte Zugriffe abgelehnt.


GUELTIGE_STATUS = ["OFFEN", "EINGEBUCHT", "BESTANDEN"]   # erlaubte Werte


# 1. Die Klasse Modulbelegung
class Modulbelegung:
    def __init__(self, modul_titel):
        self.modul_titel = modul_titel
        self._status = "OFFEN"           # intern, Startwert
        self._note = None                # noch keine Note

    @property
    def status(self):                    # nur lesen
        return self._status

    @property
    def note(self):                      # nur lesen
        return self._note

    def bearbeiten(self, status, note=None):
        # a) Gibt es den Status?
        if status not in GUELTIGE_STATUS:
            raise ValueError("Ungültiger Status: " + status)

        # b) Wenn eine Note da ist: passt sie?
        if note is not None:
            if status != "BESTANDEN":
                raise ValueError("Eine Note gibt es nur bei BESTANDEN.")
            if note < 1.0 or note > 4.0:
                raise ValueError("Die Note muss zwischen 1,0 und 4,0 liegen.")

        # c) Alles ok: übernehmen
        self._status = status
        self._note = note


# 2. Richtige Eingaben
mathe = Modulbelegung("Mathematik: Analysis")
print("Start:      ", mathe.status, mathe.note)

mathe.bearbeiten("EINGEBUCHT")
print("Eingebucht: ", mathe.status, mathe.note)

mathe.bearbeiten("BESTANDEN", 1.7)
print("Bestanden:  ", mathe.status, mathe.note)

projekt = Modulbelegung("Projekt ohne Note")
projekt.bearbeiten("BESTANDEN")          # bestanden ohne Note
print("Ohne Note:  ", projekt.status, projekt.note)

# 3. Falsche Eingaben
try:
    mathe.bearbeiten("OFFEN", 2.0)
except ValueError as fehler:
    print("Abgelehnt:  ", fehler)

try:
    mathe.bearbeiten("BESTANDEN", 6.0)
except ValueError as fehler:
    print("Abgelehnt:  ", fehler)

print("Unverändert:", mathe.status, mathe.note)

# 4. Direkt setzen geht nicht
try:
    mathe.note = 2.0
except AttributeError:
    print("Abgelehnt:   note kann man nur lesen")