"""Startpunkt: baut alle Schichten zusammen und startet das Dashboard."""

import os

from controller.dashboard_controller import DashboardController
from repository.json_student_repository import JsonStudentRepository
from service.fortschritt_service import FortschrittService
from view.dashboard_view import DashboardView

# Pfade relativ zu dieser Datei, damit der Start aus jedem Ordner klappt
ORDNER = os.path.dirname(os.path.abspath(__file__))
FORTSCHRITT = os.path.join(ORDNER, "daten", "fortschritt.json")
STARTDATEN = os.path.join(ORDNER, "daten", "startdaten.json")


class DashboardApp:
    """Erzeugt alle Teile, verbindet sie und startet das Fenster."""

    def start(self):
        """Lädt den Fortschritt (beim ersten Start die Startdaten)."""
        repository = JsonStudentRepository(FORTSCHRITT)
        student = repository.lade()
        if student is None:
            # erster Start: noch kein Fortschritt gespeichert
            student = JsonStudentRepository(STARTDATEN).lade()

        service = FortschrittService()
        controller = DashboardController(student, repository, service)
        view = DashboardView(controller)
        view.zeige(controller.lade_dashboard_daten())
        view.mainloop()


if __name__ == "__main__":
    DashboardApp().start()
