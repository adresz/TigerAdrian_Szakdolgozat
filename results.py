import csv
from datetime import datetime

from config import BASE_DIR

FIELDS = [
    "modell", "dokumentum", "nyelv", "formátum", "sorszám",
    "kérdés", "elvárt válasz", "kapott válasz",
    "visszakeresett dokumentum", "visszakeresés eredménye", "helyesség",
]
