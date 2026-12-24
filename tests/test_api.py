"""L'API répond, et le modèle livré classe correctement deux patients du jeu de données."""

import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

SANS_RISQUE = {
    "age": 64,
    "pressurehigh": 160,
    "pressurelow": 83,
    "glucose": 160,
    "kcm": 1.8,
    "troponin": 0.012,
    "impluse": 66,
}
A_RISQUE = {
    "age": 21,
    "pressurehigh": 98,
    "pressurelow": 46,
    "glucose": 296,
    "kcm": 6.75,
    "troponin": 1.06,
    "impluse": 94,
}


@pytest.mark.parametrize(
    ("patient", "attendu"), [(SANS_RISQUE, "Négatif"), (A_RISQUE, "Positif")]
)
def test_prediction(patient, attendu):
    reponse = client.post("/predict", json=patient)
    assert reponse.status_code == 200
    assert reponse.json() == {"prediction": attendu}


def test_age_impossible_refuse():
    assert client.post("/predict", json={**SANS_RISQUE, "age": 200}).status_code == 422
