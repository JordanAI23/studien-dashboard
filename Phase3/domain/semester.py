class Semester:
    """Ein Semester laut Studienablaufplan."""

    def __init__(self, nummer):
        self._nummer = nummer
        self._module = []

    @property
    def nummer(self):
        return self._nummer

    @property
    def module(self):
        return self._module

    def fuege_modul_hinzu(self, modul):
        """Aggregation: Modul von außen."""
        self._module.append(modul)

    @property
    def summe_ects(self):
        """Abgeleitet: Summe der ECTS aller Module im Semester."""
        summe = 0
        for modul in self._module:
            summe += modul.ects
        return summe

    ## !!! innen: mit Unterstrich (_module
