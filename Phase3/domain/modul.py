"""Domain-Schicht: Klasse Modul."""


class Modul:
    """Ein Modul aus dem Studienablaufplan."""

    def __init__(self, titel, ects, pruefungsform):
        self._titel = titel
        self._ects = ects
        self._pruefungsform = pruefungsform

    @property
    def titel(self):
        return self._titel

    @property
    def ects(self):
        return self._ects

    @property
    def pruefungsform(self):
        return self._pruefungsform
