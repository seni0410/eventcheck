# eventcheck
Billetterie et contrôle d'accès par QR code pour clubs étudiants - Projet GL ESTIN 2026/2027

![CI](https://github.com/seni0410/eventcheck/actions/workflows/ci.yml/badge.svg)

## Présentation
EventCheck permet aux clubs scientifiques et associations de gérer les inscriptions à leurs conférences et hackathons. Le participant réserve un billet et reçoit un QR code signé. L'organisateur le scanne à l'entrée.

## Équipe
| Membre | Responsabilité |
|---|---|
| Inès Malika Bessam | Backend FastAPI, authentification, QR code, scan |
| Sara Djenadi | Base de données, réservation atomique, CI |
| Sonia Khereddine | Frontend React |

## Fonctionnalités

### Participant
- Inscription et connexion
- Liste et fiche des événements, places restantes par catégorie
- Réservation d'un billet
- Liste de ses billets avec QR code
- Météo des événements en extérieur dans les 7 prochains jours

### Organisateur
- Liste de ses événements
- Page de scan : caméra ou saisie manuelle
- Création, modification et suppression d'événements : disponibles dans l'API, écrans à venir

## Règles métier
- **Pas de survente :** le quota d'une catégorie ne peut pas être dépassé.
- **Un billet par personne et par événement**, garanti par la base.
- **Anti-fraude :** le QR contient un jeton signé avec HMAC-SHA256.
- **Usage unique :** au premier scan, le billet passe de `VALID` à `USED`.

## Technologies
| Partie | Outils |
|---|---|
| Frontend | React, Vite, Tailwind CSS, Zustand, React Router, Axios |
| Backend | Python, FastAPI, SQLAlchemy, Alembic, Pydantic |
| Base de données | PostgreSQL (Neon) |
| Sécurité | JWT, bcrypt, HMAC |
| Service externe | Open-Meteo |

## Structure du dépôt
```
backend/    API FastAPI (routes, services, dépôts, modèles), migrations, tests
frontend/   Application React (pages, composants, appels API)
docs/       Diagrammes UML et décisions d'architecture
.github/    Pipeline d'intégration continue
```

## Application en ligne
- Frontend : à venir
- API : à venir

## Lancer en local

Prérequis : Python 3.12 ou 3.13 (la CI utilise 3.13), Node.js, une base PostgreSQL.

### 1. Backend
Copier `.env.example` vers `backend/.env` et remplacer les valeurs factices.

| Variable | Rôle |
|---|---|
| `DATABASE_URL` | Connexion à PostgreSQL |
| `JWT_SECRET` | Signature des jetons de connexion |
| `HMAC_SECRET` | Signature des QR codes (différent de `JWT_SECRET`) |
| `CORS_ORIGINS` | Adresses du frontend autorisées |

Générer un secret : `python3 -c "import secrets; print(secrets.token_urlsafe(48))"`

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate    # Windows : .venv\Scripts\Activate.ps1
pip install -r requirements.txt
alembic upgrade head
python seed.py
uvicorn app.main:app --reload
```

API : http://localhost:8000 (documentation interactive sur `/docs`)

### 2. Frontend
Dans un second terminal :

```bash
cd frontend
cp .env.example .env    # VITE_API_URL = adresse de l'API
npm install
npm run dev
```

Application : http://localhost:5173

## Comptes de démonstration
Créés par `seed.py` :

| Rôle | E-mail | Mot de passe |
|---|---|---|
| Organisateur | organisateur@example.com | Demo1234! |
| Participant | participant@example.com | Demo1234! |

## Principales routes de l'API
| Méthode et route | Rôle | Action |
|---|---|---|
| `GET /health` | Public | Vérifier que l'API répond |
| `POST /auth/register` | Public | Créer un compte |
| `POST /auth/login` | Public | Se connecter |
| `GET /auth/me` | Connecté | Profil |
| `GET /events` et `GET /events/{id}` | Connecté | Consulter |
| `POST /events` | Organisateur | Créer un événement |
| `PATCH` et `DELETE /events/{id}` | Organisateur propriétaire | Modifier, supprimer |
| `POST /events/{id}/tickets` | Participant | Réserver |
| `GET /me/tickets` | Participant | Mes billets |
| `GET /tickets/{id}/qr` | Participant | Jeton du QR code |
| `POST /scan` | Organisateur propriétaire | Valider un billet |
| `GET /events/{id}/weather` | Connecté | Météo |

## Tests et qualité
Backend (depuis `backend/`) :

```bash
pip install -r requirements-dev.txt
ruff check .
black --check .
python -m pytest
```

Les tests d'intégration demandent `TEST_DATABASE_URL`. Utiliser une base réservée aux tests, jamais la base de développement.

Frontend (depuis `frontend/`) :

```bash
npm run lint
npm run format:check
npm run build
```

La CI GitHub Actions vérifie actuellement le backend.

## Documentation
- [Contrat d'API](docs/api-contract.md)
- [Diagramme de classes](docs/diagramme-classes.md)
- [Diagramme d'activité](docs/diagramme-activite.md)
- [Diagramme de séquence du scan](docs/diagramme-sequence-scan.md)
- [Diagramme d'états du billet](docs/diagramme-etats-billet.md)
- [Diagramme de déploiement](docs/diagramme-deploiement.md)
- [ADR sécurité](docs/adr/ADR-001-securite.md)
