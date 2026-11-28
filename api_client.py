import requests

# Shared token for the whole project (kept in config.py, which is not uploaded to GitHub)
from config import TOKEN

# Headers sent with every request to the apiperu.dev API
HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json",
    "Authorization": f"Bearer {TOKEN}",
}


def consultar_dni(dni):
    """Look up a person by DNI using the apiperu.dev API.

    Return a dictionary with the person's data, or None if the request fails.
    """
    url = "https://apiperu.dev/api/dni"
    response = requests.post(url, json={"dni": dni}, headers=HEADERS)

    if response.status_code == 200:
        return response.json().get("data")
    return None


def consultar_ruc(ruc):
    """Look up a company or a person with a business by RUC using the apiperu.dev API.

    Return a dictionary with the company's data, or None if the request fails.
    """
    url = "https://apiperu.dev/api/ruc"
    response = requests.post(url, json={"ruc": ruc}, headers=HEADERS)

    if response.status_code == 200:
        return response.json().get("data")
    return None