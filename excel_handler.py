import unicodedata

import pandas as pd

from api_client import consultar_dni

# Maps the Excel column names to the names used in the program
COLUMNS = {
    "Nombres*": "first_names",
    "ApPaterno*": "paternal_surname",
    "ApMaterno": "maternal_surname",
    "NumIdent*": "dni",
}


def clean_dni(value):
    """Return the DNI as clean text: no spaces, no '.0', and 8 digits with leading zeros."""
    text = str(value).strip()
    if text.endswith(".0"):
        text = text[:-2]
    return text.zfill(8) if text.isdigit() else text


def read_workers(file_name):
    """Read the 'Afiliados' sheet of an Excel file and return a list of workers (dictionaries)."""
    table = pd.read_excel(file_name, sheet_name="Afiliados", dtype=str)
    table = table[list(COLUMNS.keys())].rename(columns=COLUMNS)
    table = table.dropna(subset=["dni"])
    table["dni"] = table["dni"].apply(clean_dni)
    return table.fillna("").to_dict("records")


def normalize(text):
    """Return the text in uppercase, without accents and without extra spaces."""
    text = unicodedata.normalize("NFD", str(text).upper().strip())
    text = "".join(c for c in text if unicodedata.category(c) != "Mn")
    return " ".join(text.split())


def check_workers(workers):
    """Compare each worker's name with the official API data.

    Return a list of results. Each status is OK, DIFFERENT or NOT FOUND.
    """
    results = []
    for worker in workers:
        data = consultar_dni(worker["dni"])
        if data is None:
            results.append({"worker": worker, "status": "NOT FOUND", "official": None})
            continue
        official = {
            "first_names": data["nombres"],
            "paternal_surname": data["apellido_paterno"],
            "maternal_surname": data["apellido_materno"],
        }
        same = all(normalize(worker[key]) == normalize(value) for key, value in official.items())
        results.append({"worker": worker, "status": "OK" if same else "DIFFERENT", "official": official})
    return results


if __name__ == "__main__":
    # Quick test: check an Excel file and count each status
    name = input("Excel file name (with .xls): ")
    workers = read_workers(name)
    results = check_workers(workers)
    for status in ("OK", "DIFFERENT", "NOT FOUND"):
        print(status, ":", sum(1 for r in results if r["status"] == status))