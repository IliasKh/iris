# Iris : identifier une espèce (données : jeu Iris de scikit-learn)
Prérequis : Python 3.11, Docker Desktop, k3d, kubectl, Terraform.

    py -3.11 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    pip install -r requirements-dev.txt
    playwright install chromium
    pytest
    uvicorn app:app
    docker build -t iris .
    cd infra ; terraform init ; terraform apply ; terraform plan

Retour arrière : `kubectl rollout undo deploy/iris`
Suppression : `terraform destroy`
