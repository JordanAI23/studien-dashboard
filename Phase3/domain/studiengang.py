"""Domain-Schicht: Klasse Studiengang (enthält die Semester)."""

from domain.semester import Semester


class Studiengang:
    """Ein Studiengang; erzeugt seine Semester selbst."""

    def __init__(self, bezeichnung, abschluss, zeitmodell, gesamt_ects):
        self._bezeichnung = bezeichnung
        self._abschluss = abschluss
        self._zeitmodell = zeitmodell
        self._gesamt_ects = gesamt_ects
        self._semester = []

        anzahl = self._zeitmodell.value // 6
        for nummer in range(1, anzahl + 1):
            self._semester.append(Semester(nummer))

    @property
    def bezeichnung(self):
        return self._bezeichnung

    @property
    def abschluss(self):
        return self._abschluss

    @property
    def zeitmodell(self):
        return self._zeitmodell

    @property
    def gesamt_ects(self):
        return self._gesamt_ects

    @property
    def semester(self):
        return self._semester

    @property
    def regelstudienzeit_monate(self):
        """Gibt die Regelstudienzeit in Monaten zurück (36, 48 oder 72)."""
        return self._zeitmodell.value
