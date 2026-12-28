"""Domain-Schicht: Klasse Student (Verwaltung seiner Belegungen)."""

from domain.modulbelegung import Modulbelegung


class Student:
    """Ein Student, kennt seinen Studiengang, erzeugt seine Belegungen."""

    def __init__(self, name, startdatum, zielnote, studiengang):
        self._name = name
        self._startdatum = startdatum
        self._zielnote = zielnote
        self._studiengang = studiengang
        self._belegungen = []

    @property
    def name(self):
        return self._name

    @property
    def startdatum(self):
        return self._startdatum

    @property
    def zielnote(self):
        return self._zielnote

    @property
    def studiengang(self):
        return self._studiengang

    @property
    def belegungen(self):
        return self._belegungen

    def belege(self, modul):
        """Erzeugt eine neue Belegung für das Modul (Komposition)."""
        belegung = Modulbelegung(modul)
        self._belegungen.append(belegung)
