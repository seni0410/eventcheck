# Diagramme de déploiement

Architecture de production d'EventCheck : trois hébergeurs et une API externe.

```mermaid
flowchart LR
    subgraph Client["Poste de l'utilisateur"]
        B["Navigateur web<br/>(organisateur, participant)"]
    end

    subgraph Vercel["Vercel"]
        F["Frontend React<br/>(site statique)"]
    end

    subgraph Render["Render (Francfort)"]
        A["API FastAPI<br/>uvicorn, Python 3.13.9"]
    end

    subgraph Neon["Neon (Francfort)"]
        D[("PostgreSQL<br/>users, events, ticket_categories,<br/>tickets, scan_logs, weather_cache")]
    end

    M["Open-Meteo<br/>(API météo externe)"]

    B -- "HTTPS : charge l'application" --> F
    B -- "HTTPS, JSON, jeton JWT" --> A
    A -- "PostgreSQL via TLS (sslmode=require)" --> D
    A -- "HTTPS, délai max 3 s" --> M
```

## Variables d'environnement (noms uniquement)

| Variable | Hébergeur | Rôle |
|---|---|---|
| `DATABASE_URL` | Render | Connexion à Neon |
| `JWT_SECRET` | Render | Signature des jetons de connexion |
| `HMAC_SECRET` | Render | Signature des QR codes (valeur différente de `JWT_SECRET`) |
| `CORS_ORIGINS` | Render | Adresse du frontend autorisé à appeler l'API |
| `PYTHON_VERSION` | Render | Version de Python (3.13.9) |

Les valeurs ne sont jamais dans Git : elles sont saisies directement dans les réglages de Render.

## Choix de déploiement

- Le frontend est un site statique servi par Vercel : il ne parle qu'à l'API.
- Seule l'API accède à la base et à Open-Meteo : le navigateur ne voit jamais la base.
- L'API et la base sont dans la même région (Francfort) pour limiter la latence.
- L'offre gratuite de Render met l'API en veille : la première requête après une pause est lente.