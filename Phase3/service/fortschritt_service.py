"""Service-Schicht: berechnet alle Kennzahlen des Dashboards."""

from datetime import date

from domain.enums import Status


class FortschrittService:
    """Berechnet Kennzahlen aus dem Studenten."""

    def berechne_erreichte_ects(self, student):
        """Summiert die ECTS aller bestandenen Module."""
        summe = 0
        for belegung in student.belegungen:
            if belegung.status == Status.BESTANDEN:
                summe += belegung.modul.ects
        return summe

    def berechne_notendurchschnitt(self, student):
        """Berechnet den ECTS-gewichteten Schnitt; None ohne Note."""
        summe_gewichtet = 0
        summe_ects = 0
        for belegung in student.belegungen:
            if (belegung.status == Status.BESTANDEN
                    and belegung.note is not None):
                summe_gewichtet += belegung.note * belegung.modul.ects
                summe_ects += belegung.modul.ects
        if summe_ects == 0:
            return None
        return round(summe_gewichtet / summe_ects, 2)

    def berechne_enddatum(self, student):
        """Berechnet das Enddatum aus Start und Regelstudienzeit."""
        start = student.startdatum
        dauer = student.studiengang.regelstudienzeit_monate

        # Monate ab 0 zählen (Januar = 0), damit // und % passen
        monate = start.month - 1 + dauer
        jahr = start.year + monate // 12
        monat = monate % 12 + 1

        try:
            return date(jahr, monat, start.day)
        except ValueError:  # Tag fehlt im Zielmonat, z. B. 31. April
            return date(jahr, monat, 28)

    def berechne_restmonate(self, student, stichtag):
        """Berechnet die Monate bis zum Ende, mindestens 0."""
        start = student.startdatum
        vorbei_monate = ((stichtag.year - start.year) * 12
                         + stichtag.month - start.month)
        dauer = student.studiengang.regelstudienzeit_monate
        verbleibende_monate = dauer - vorbei_monate
        if verbleibende_monate < 0:
            verbleibende_monate = 0
        return verbleibende_monate

    def berechne_soll_ects(self, student, stichtag):
        """Berechnet die ECTS, die bis zum Stichtag erreicht sein sollten."""
        start = student.startdatum
        vorbei_monate = ((stichtag.year - start.year) * 12
                         + stichtag.month - start.month)
        dauer = student.studiengang.regelstudienzeit_monate
        gesamt = student.studiengang.gesamt_ects

        soll = vorbei_monate * gesamt // dauer
        if soll < 0:
            soll = 0
        if soll > gesamt:
            soll = gesamt
        return soll

    def ist_im_zeitplan(self, student, stichtag):
        """Prüft, ob die erreichten ECTS mindestens dem Soll entsprechen."""
        erreicht = self.berechne_erreichte_ects(student)
        soll = self.berechne_soll_ects(student, stichtag)
        return erreicht >= soll
