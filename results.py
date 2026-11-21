import csv
from datetime import datetime

from config import BASE_DIR

FIELDS = [
    "modell", "dokumentum", "nyelv", "formátum", "sorszám",
    "kérdés", "elvárt válasz", "kapott válasz",
    "visszakeresett dokumentum", "visszakeresés eredménye", "helyesség",
]

def create_file():
    folder = BASE_DIR / "results"
    folder.mkdir(exist_ok=True)
    path = folder / f"results_{datetime.now()}.csv"

    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        csv.DictWriter(f, fieldnames=FIELDS, delimiter=";").writeheader()

    return path

def save_result(path, row):
    with open(path, "a", newline="", encoding="utf-8-sig") as f:
        csv.DictWriter(f, fieldnames=FIELDS, delimiter=";").writerow(row)