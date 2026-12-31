# Iris : identifier une espèce d'iris

Application web de classification des iris (données : jeu Iris de scikit-learn).
L'utilisateur saisit quatre mesures en cm (longueur et largeur du sépale et du pétale)
et obtient l'espèce prédite (setosa, versicolor ou virginica), les probabilités et la
version du modèle. Une valeur vide, nulle, négative ou supérieure à 10 est refusée
avec une erreur 422.

- Dépôt : https://github.com/IliasKh/iris
- URL de l'application : http://localhost:8090 (cluster k3d local)
- Exemple à essayer : 5,1 ; 3,5 ; 1,4 ; 0,2 → setosa
- Routes : `GET /` (page), `POST /predict`, `GET /health`

## Prérequis

Python 3.11, Docker Desktop, k3d, kubectl, Terraform.

## Tester

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
playwright install chromium
python -m pytest
```

## Lancer en local

```powershell
uvicorn app:app
# puis ouvrir http://127.0.0.1:8000
```

## Construire l'image

```powershell
docker build -t iris .
docker run -p 8000:8000 iris
```

## Infrastructure (cluster k3d)

```powershell
cd infra
terraform init
terraform apply
terraform plan
```

## Déployer

Le travail se fait sur la branche `develop`. Chaque pull request vers `main` lance
les tests et l'analyse SonarQube Cloud (Quality Gate). Après fusion sur `main`,
GitHub Actions construit l'image, la teste (health + prédiction), la publie dans
GHCR avec un tag égal au SHA court du commit (`ghcr.io/iliaskh/iris:<SHA>`), puis la
déploie sur le cluster k3d via un runner auto-hébergé et vérifie
`http://localhost:8090/health`.

## Revenir à la version précédente

```powershell
kubectl rollout undo deploy/iris
```

## Supprimer les ressources

```powershell
cd infra
terraform destroy
```

## Variables et secrets

Aucune valeur sensible n'est dans le code. Exemple de variables (sans valeurs) :

```text
MODEL_VERSION=<SHA court du commit, passé en argument de build>
SONAR_TOKEN=<secret GitHub, jamais commité>
```

Le poids du modèle (`model.joblib`) est entraîné pendant la construction de
l'image Docker et inclus dans l'image. Les paramètres d'entraînement sont dans
`train.py`.
