"""Controller-Schicht: DTOs für die Übergabe an die View."""

from dataclasses import dataclass
from datetime import date

from domain.enums import Status


@dataclass(frozen=True)
class ModulZeile:
    """Eine Zeile der Modultabelle für die View."""
    semester: int
    titel: str
    ects: int
    status: Status
    note: float | None  # UML [0..1]: None = noch keine Note


@dataclass(frozen=True)
class DashboardDaten:
    """Alle Werte, die das Dashboard anzeigt."""
    name: str
    studiengang: str
    notendurchschnitt: float | None  # UML [0..1]: None = keine Note
    zielnote: float
    erreichte_ects: int
    soll_ects: int
    gesamt_ects: int
    restmonate: int
    enddatum: date
    im_zeitplan: bool
    module: list[ModulZeile]
