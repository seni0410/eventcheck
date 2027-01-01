# Contrat d'API EventCheck

Version 1, à modifier uniquement avec l'accord des trois membres.

## Conventions

- Format : JSON. Dates au format ISO 8601 avec fuseau (`2026-12-30T18:00:00+01:00`).
- Authentification : `Authorization: Bearer <access_token>` (JWT, expiration 60 min).
- Format d'erreur unique :
  ```json
  { "detail": "Message lisible", "code": "SOLD_OUT" }
  ```
- Codes HTTP : 200, 201, 204, 400, 401, 403, 404, 409, 422.
- Rôles : `ORGANIZER`, `PARTICIPANT`.

## Authentification

| Méthode | Route | Accès | Corps | Réponses |
|---|---|---|---|---|
| POST | `/auth/register` | public | `{email, password, role}` | 201 `{id, email, role}` ; 409 `EMAIL_TAKEN` ; 422 |
| POST | `/auth/login` | public | `{email, password}` | 200 `{access_token, token_type: "bearer", expires_in}` ; 401 `INVALID_CREDENTIALS` |
| GET | `/auth/me` | connecté | | 200 `{id, email, role}` ; 401 |

## Événements

| Méthode | Route | Accès | Corps | Réponses |
|---|---|---|---|---|
| GET | `/events` | public | query : `limit`, `offset`, `q` | 200 liste d'événements avec places restantes |
| GET | `/events/{id}` | public | | 200 événement + catégories (`name`, `quota`, `sold`) ; 404 |
| POST | `/events` | ORGANIZER | `{title, description, location, starts_at, is_outdoor, latitude, longitude}` | 201 ; 403 ; 422 |
| PATCH | `/events/{id}` | ORGANIZER propriétaire | champs modifiables | 200 ; 403 ; 404 |
| DELETE | `/events/{id}` | ORGANIZER propriétaire | | 204 ; 403 ; 404 ; 409 `HAS_TICKETS` |
| POST | `/events/{id}/categories` | ORGANIZER propriétaire | `{name, quota}` | 201 ; 403 ; 409 `CATEGORY_EXISTS` ; 422 |

## Billets

| Méthode | Route | Accès | Corps | Réponses |
|---|---|---|---|---|
| POST | `/events/{id}/tickets` | PARTICIPANT | `{category_id}` | 201 `{id, event_id, category_id, status: "VALID"}` ; 409 `ALREADY_BOOKED` ou `SOLD_OUT` ; 404 ; 403 |
| GET | `/me/tickets` | connecté | | 200 liste (billet + événement + catégorie) |
| GET | `/tickets/{id}/qr` | propriétaire du billet | | 200 `{ticket_id, token}` (le QR est dessiné côté frontend à partir de `token`) ; 403 ; 404 |

## Scan (contrôle d'accès)

| Méthode | Route | Accès | Corps | Réponses |
|---|---|---|---|---|
| POST | `/scan` | ORGANIZER propriétaire de l'événement | `{event_id, token}` | voir ci-dessous |
| GET | `/events/{id}/scans` | ORGANIZER propriétaire | query : `limit`, `offset` | 200 `{valid_count, entries: [{ticket_id, result, scanned_at}]}` ; 403 |

Réponse de `POST /scan` : **200** avec `{ "result", "ticket_id", "scanned_at", "used_at" }`. Le champ `result` indique le résultat du contrôle :

| `result` | Signification | `ticket_id` | `used_at` |
|---|---|---|---|
| `VALID` | Billet valide, désormais marqué utilisé | id du billet | heure de ce scan |
| `ALREADY_USED` | Billet déjà scanné | id du billet | heure du **premier** scan |
| `WRONG_EVENT` | Billet d'un autre événement | id du billet | `null` |
| `INVALID` | QR falsifié ou illisible | `null` | `null` |

Exemple (`ALREADY_USED`) : `{ "result": "ALREADY_USED", "ticket_id": 12, "scanned_at": "2026-12-30T18:09:40+01:00", "used_at": "2026-12-30T18:02:11+01:00" }`

Autres réponses : **403** si l'organisateur n'est pas propriétaire de l'événement ou si l'utilisateur est un participant ; **404** si l'événement n'existe pas ; **422** si le corps est mal formé.

Chaque tentative (réussie ou non) est enregistrée dans `scan_logs`.

## Météo et santé

| Méthode | Route | Accès | Réponses |
|---|---|---|---|
| GET | `/events/{id}/weather` | public | 200 `{available: true, temperature, condition, ...}` ou `{available: false}` (événement en intérieur, à plus de 7 jours, ou service indisponible) ; 404 |
| GET | `/health` | public | 200 `{status: "ok"}` |

## Règles métier rappelées

- Un participant ne peut réserver qu'**un** billet par événement.
- La somme des billets vendus d'une catégorie ne dépasse jamais son quota.
- Un billet passe de `VALID` à `USED` une seule fois ; le second scan renvoie `ALREADY_USED`.