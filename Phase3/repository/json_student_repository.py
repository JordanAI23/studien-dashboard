"""Repository-Schicht: Speicherung des Studenten als JSON-Datei."""

import json
import os
from datetime import date

from domain.enums import Status, Zeitmodell, Pruefungsform, Abschluss
from domain.modul import Modul
from domain.studiengang import Studiengang
from domain.student import Student
from repository.student_repository import StudentRepository


class JsonStudentRepository(StudentRepository):
    """Lädt und speichert den Studenten in einer JSON-Datei."""

    def __init__(self, dateipfad):
        self._dateipfad = dateipfad

    def lade(self):
        """Lädt den Studenten aus der Datei; None, wenn sie fehlt."""
        if not os.path.exists(self._dateipfad):
            return None

        with open(self._dateipfad, "r", encoding="utf-8") as datei:
            daten = json.load(datei)

        # Bau Studiengang
        sg = daten["studiengang"]
        studiengang = Studiengang(
            sg["bezeichnung"],
            Abschluss[sg["abschluss"]],
            Zeitmodell[sg["zeitmodell"]],
            sg["gesamt_ects"],
        )

        # Bau Student
        student = Student(
            daten["name"],
            date.fromisoformat(daten["startdatum"]),
            daten["zielnote"],
            studiengang,
        )

        # Bau Semester, Module und Belegungen
        for sem_daten in sg["semester"]:
            semester = studiengang.semester[sem_daten["nummer"] - 1]
            for m in sem_daten["module"]:
                modul = Modul(
                    m["titel"],
                    m["ects"],
                    Pruefungsform[m["pruefungsform"]],
                )
                semester.fuege_modul_hinzu(modul)
                student.belege(modul)
                # [-1] = gerade angelegte Belegung
                belegung = student.belegungen[-1]
                belegung.bearbeiten(Status[m["status"]], m["note"])

        return student

    def speichere(self, student):
        """Speichert den Studenten mit Status und Noten als JSON-Datei."""
        studiengang = student.studiengang

        # Semester und Module → Listen
        semester_liste = []
        for semester in studiengang.semester:
            module_liste = []
            for modul in semester.module:
                # passende Belegung zum Modul suchen (Status und Note)
                for belegung in student.belegungen:
                    if belegung.modul is modul:
                        module_liste.append({
                            "titel": modul.titel,
                            "ects": modul.ects,
                            "pruefungsform": modul.pruefungsform.name,
                            "status": belegung.status.name,
                            "note": belegung.note,
                        })
            semester_liste.append({
                "nummer": semester.nummer,
                "module": module_liste,
            })

        # Gesamtes dict
        daten = {
            "name": student.name,
            "startdatum": student.startdatum.isoformat(),
            "zielnote": student.zielnote,
            "studiengang": {
                "bezeichnung": studiengang.bezeichnung,
                "abschluss": studiengang.abschluss.name,
                "zeitmodell": studiengang.zeitmodell.name,
                "gesamt_ects": studiengang.gesamt_ects,
                "semester": semester_liste,
            },
        }

        # Datei schreiben
        with open(self._dateipfad, "w", encoding="utf-8") as datei:
            json.dump(daten, datei, ensure_ascii=False, indent=2)
