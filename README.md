# Prédiction du risque cardiovasculaire

Classer un patient comme positif ou négatif à partir de sept mesures médicales, avec une API FastAPI qui enregistre les patients dans SQLite.

Projet d'apprentissage réalisé avec Assma Ibikas et Fatima Machay. Il ne doit pas servir à un diagnostic.

## Résultats

Sur 396 patients de test (1 319 au total), le Random Forest et XGBoost atteignent tous deux **98 % d'exactitude**.

Ce score s'explique presque entièrement par deux marqueurs sanguins, la troponine et la CK-MB (`kcm`) : un arbre de trois niveaux qui n'utilise qu'eux obtient déjà 98 %. Sans eux, un Random Forest tombe à 61 %, soit le score obtenu en répondant toujours « positif ». Le modèle retrouve donc un résultat d'analyse ; il n'anticipe pas un risque à partir du profil du patient.

## Démarrage

```bash
git clone https://github.com/manalfarouq/cardiovascular-risk-prediction.git
cd cardiovascular-risk-prediction
pip install -r requirements.txt
uvicorn app.main:app --reload
```

| Route | Rôle |
|---|---|
| `POST /predict` | résultat positif ou négatif |
| `POST /patients/` | enregistrer un patient |
| `GET /patients/`, `GET /patients/{id}` | consulter les patients |

L'exploration et l'entraînement sont dans [EDA_ML.ipynb](src/EDA_ML.ipynb), qui demande aussi `xgboost`.

## Limites

- Pas d'authentification. Les tests ne couvrent que la prédiction, pas l'enregistrement des patients.
- Un seul découpage entraînement et test, sur un petit jeu de données.
