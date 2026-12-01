from enum import Enum


class Status(Enum):
    """Zustand einer Modulbelegung."""
    OFFEN = "offen"
    EINGEBUCHT = "eingebucht"
    BESTANDEN = "bestanden"


class Zeitmodell(Enum):
    """Studienmodell, der Wert ist die Regelstudienzeit in Monaten."""
    VOLLZEIT = 36
    TEILZEIT_I = 48
    TEILZEIT_II = 72


class Pruefungsform(Enum):
    """Prüfungsform eines Moduls."""
    KLAUSUR = "Klausur"
    ADVANCED_WORKBOOK = "Advanced Workbook"
    PORTFOLIO = "Portfolio"
    PROJEKTBERICHT = "Projektbericht"
    FALLSTUDIE = "Fallstudie"
    FACHPRAESENTATION = "Fachpräsentation"
    SEMINARARBEIT = "Seminararbeit"


class Abschluss(Enum):
    """Abschlussart eines Studiengangs."""
    BACHELOR = "Bachelor"
    MASTER = "Master"

