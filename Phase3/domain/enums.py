"""Domain-Schicht: feste Wertelisten (Enums)."""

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
    # Bachelorarbeit und Kolloquium: laut Studienablaufplan eigene Formen;
    BACHELORARBEIT = "Bachelorarbeit"
    KOLLOQUIUM = "Kolloquium"
    # NOCH_OFFEN: Wahlpflicht, die Form steht erst nach der Modulwahl fest
    NOCH_OFFEN = "noch offen"


class Abschluss(Enum):
    """Abschlussart eines Studiengangs."""
    BACHELOR = "Bachelor"
    MASTER = "Master"
