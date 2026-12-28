"""Repository-Schicht: abstrakte Schnittstelle zum Laden und Speichern."""

from abc import ABC, abstractmethod


class StudentRepository(ABC):
    """Schnittstelle: lade() und speichere() muss jede Unterklasse haben."""

    @abstractmethod
    def lade(self):
        """Gibt den Studenten zurück oder None, wenn nichts gespeichert ist."""

    @abstractmethod
    def speichere(self, student):
        """Speichert den Studenten dauerhaft."""
