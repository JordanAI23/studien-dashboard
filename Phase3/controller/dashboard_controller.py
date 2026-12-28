"""Controller-Schicht: vermittelt zwischen View und den übrigen Schichten."""

from datetime import date

from controller.dashboard_daten import DashboardDaten, ModulZeile


class DashboardController:
    """Holt die Daten fürs Dashboard und führt Änderungen aus."""

    def __init__(self, student, repository, service):
        self._student = student
        self._repository = repository
        self._service = service

    def lade_dashboard_daten(self):
        """Sammelt alles, was die View anzeigt, als DashboardDaten."""
        student = self._student
        service = self._service
        heute = date.today()

        # Modulzeilen je Semester (Reiter und Kreis brauchen die Nummer)
        module = []
        for semester in student.studiengang.semester:
            for modul in semester.module:
                # passende Belegung zum Modul suchen (Status und Note)
                for belegung in student.belegungen:
                    if belegung.modul is modul:
                        module.append(ModulZeile(
                            semester.nummer,
                            modul.titel,
                            modul.ects,
                            belegung.status,
                            belegung.note,
                        ))

        # Text für die Kopfzeile
        studiengang = student.studiengang
        studiengang_text = (studiengang.bezeichnung + " · "
                            + str(studiengang.regelstudienzeit_monate)
                            + " Monate Regelstudienzeit")

        # Kennzahlen vom Service (vorab in Variablen, für kurze Zeilen)
        notendurchschnitt = service.berechne_notendurchschnitt(student)
        erreicht = service.berechne_erreichte_ects(student)
        soll = service.berechne_soll_ects(student, heute)
        rest = service.berechne_restmonate(student, heute)
        ende = service.berechne_enddatum(student)
        im_plan = service.ist_im_zeitplan(student, heute)

        return DashboardDaten(
            name=student.name,
            studiengang=studiengang_text,
            notendurchschnitt=notendurchschnitt,
            zielnote=student.zielnote,
            erreichte_ects=erreicht,
            soll_ects=soll,
            gesamt_ects=student.studiengang.gesamt_ects,
            restmonate=rest,
            enddatum=ende,
            im_zeitplan=im_plan,
            module=module,
        )

    def bearbeite_modul(self, modul_titel, status, note=None):
        """Ändert eine Belegung und speichert; Fehler → ValueError."""
        for belegung in self._student.belegungen:
            if belegung.modul.titel == modul_titel:
                belegung.bearbeiten(status, note)
                self._repository.speichere(self._student)
                return
        raise ValueError("Modul nicht gefunden: " + modul_titel)
