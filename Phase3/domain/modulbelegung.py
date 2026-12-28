"""Domain-Schicht: Klasse Modulbelegung (Status und Note eines Moduls)."""

from domain.enums import Status


class Modulbelegung:
    """Verbindet den Studenten mit einem Modul."""

    def __init__(self, modul):
        self._modul = modul
        self._status = Status.OFFEN
        self._note = None  # UML [0..1]: None = noch keine Note

    @property
    def modul(self):
        return self._modul

    @property
    def status(self):
        return self._status

    @property
    def note(self):
        return self._note

    def bearbeiten(self, status, note=None):
        """Ändert Status und Note nach Prüfung der Regeln.

        Eine Note gibt es nur bei BESTANDEN und nur zwischen 1,0 und 4,0.
        Bei Verstoß → ValueError, das Objekt bleibt unverändert.
        """
        if not isinstance(status, Status):
            raise ValueError("Ungültiger Status")

        if note is not None:
            if status != Status.BESTANDEN:
                raise ValueError("Eine Note gibt es nur bei BESTANDEN.")
            if note < 1.0 or note > 4.0:
                raise ValueError("Die Note muss zwischen 1,0 und 4,0 liegen.")

        self._status = status
        self._note = note
