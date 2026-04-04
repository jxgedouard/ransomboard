# RansomBoard

Dashboard de Threat Intelligence pour le suivi de l'activité des groupes ransomware.

## Stack technique
- Backend : Python 3.12, Flask, SQLite
- Frontend : Vue.js 3, Vite, Chart.js (en cours)
- Infra : Docker (à venir)

## Lancement du backend

cd backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python3 run.py

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| GET /health | Statut de l'API |
| GET /api/posts | Liste des posts avec filtres |
| GET /api/posts/recent | 20 derniers posts |
| GET /api/groups | Groupes triés par activité |
| GET /api/stats | Statistiques globales |
| GET /api/timeline | Activité par mois |