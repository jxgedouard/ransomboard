# RANSOMBOARD

> Dashboard de Threat Intelligence pour le suivi en temps réel de l'activité des groupes ransomware.

![RansomBoard Dashboard](screenshot.png)

## Stack technique

| Couche | Technologie |
|--------|-------------|
| Backend | Python 3.12, Flask, SQLite |
| Frontend | Vue.js 3, Vite, Chart.js |
| Infra | Docker, Docker Compose, Nginx |
| Tests | pytest |

## Architecture
```
[ransomwatch / GitHub]
        ↓ JSON publics
[Python fetcher]
        ↓
[SQLite — ransomboard.db]
        ↓
[API REST Flask — port 5001]
  /api/posts · /api/groups · /api/stats · /api/timeline
        ↓
[Vue.js SPA — Nginx port 8080]
  StatsCards · TimelineChart · GroupTable · RecentFeed · FilterBar
```

## Lancement en une commande
```bash
git clone https://github.com/jxgedouard/ransomboard.git
cd ransomboard
docker compose up
```

Ouvre http://localhost:8080

## Endpoints API

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | /health | Statut de l'API |
| GET | /api/posts | Liste des revendications (filtres: group, limit) |
| GET | /api/posts/recent | 20 dernières revendications |
| GET | /api/groups | Groupes triés par activité |
| GET | /api/stats | Statistiques globales |
| GET | /api/timeline | Activité agrégée par mois |

## Structure du projet
```
ransomboard/
├── backend/
│   ├── app/
│   │   ├── routes/      ← Endpoints Flask (posts, groups, stats, health)
│   │   ├── services/    ← Logique métier (fetcher, inserter, services)
│   │   └── models/      ← Initialisation SQLite
│   ├── tests/           ← Tests pytest
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/  ← Composants Vue.js
│   │   └── api.js       ← Service centralisé appels API
│   ├── nginx.conf
│   └── Dockerfile
└── docker-compose.yml
```

## Tests
```bash
cd backend
source venv/bin/activate
python3 -m pytest -v
```

## Améliorations futures

- Migration vers Elasticsearch pour indexation full-text
- Enrichissement MITRE ATT&CK (TTPs par groupe)
- Sources OSINT supplémentaires (Shodan, VirusTotal)
- Système d'alertes email sur nouveaux posts
- Authentification utilisateur
- Déploiement GCP (Google Cloud Platform)