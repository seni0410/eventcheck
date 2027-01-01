# ADR-001 : Sécurité de l'authentification, des droits et des QR codes

- **Statut** : accepté
- **Date** : 2026-12-26
- **Auteure** : Ines Malika Bessam (backend)
- **Ticket** : SCRUM-47

## Contexte

EventCheck gère des comptes, des billets et un contrôle d'accès. Trois risques principaux :

1. quelqu'un vole ou devine un mot de passe ;
2. quelqu'un fabrique un faux QR code, ou rejoue un billet déjà utilisé ;
3. un utilisateur accède aux données d'un autre (billets, événements).

Contraintes : projet étudiant, API REST sans état, déploiement gratuit (Render, Neon, Vercel), quelques jours de développement.

## Décisions

### 1. Mots de passe : bcrypt
Les mots de passe sont hachés avec **bcrypt** (sel aléatoire intégré) dans `core/security.py`. Seul le hachage est stocké. À la connexion, l'API répond le même message (`INVALID_CREDENTIALS`, « E-mail ou mot de passe incorrect ») que l'e-mail soit inconnu ou le mot de passe faux, pour ne pas révéler quels comptes existent.

### 2. Sessions : jeton JWT (HS256, 60 minutes)
Après connexion, l'API délivre un **jeton JWT signé HS256**, valable **60 minutes**. Il est envoyé dans l'en-tête `Authorization: Bearer`. L'API n'a pas de session à stocker : elle peut tourner sur une instance Render sans état. Un jeton invalide ou expiré donne **401** (`INVALID_TOKEN`).

### 3. Droits : rôles et appartenance
- `require_role("ORGANIZER")` et `require_role("PARTICIPANT")` protègent les routes : mauvais rôle, **403**.
- Pour modifier un événement ou scanner ses billets, l'organisateur doit en être le **propriétaire** (`get_owned_event`) : sinon **403** (`FORBIDDEN`).

### 4. QR codes : jeton signé HMAC-SHA256
Le QR contient `base64url(payload).signature`, avec `payload = {"t": ticket_id, "e": event_id}`. La signature est un **HMAC-SHA256** calculé avec `HMAC_SECRET` (distinct de `JWT_SECRET`) et comparée avec `hmac.compare_digest` (comparaison à temps constant). Un jeton modifié est rejeté avant tout accès à la base (résultat `INVALID`).

### 5. Billet d'autrui : 404 et non 403
Quand un participant demande le QR d'un billet qui n'est pas le sien, l'API répond **404**, comme pour un billet qui n'existe pas. Répondre 403 confirmerait que ce billet existe.

### 6. Cohérence des données : opérations atomiques
- Réservation : `UPDATE ticket_categories SET sold = sold + 1 WHERE id = :cat AND sold < quota`, plus la contrainte unique `uq_ticket_user_event` (un billet par participant et par événement).
- Scan : `UPDATE tickets SET status='USED' WHERE id = :id AND status='VALID'`.

Ces deux requêtes empêchent la survente et le double scan, même avec des requêtes simultanées. Un test avec 5 scans parallèles le vérifie.

### 7. Secrets et configuration
- Aucun secret dans Git : `backend/.env` est ignoré, `.env.example` ne contient que des valeurs factices.
- `DATABASE_URL`, `JWT_SECRET`, `HMAC_SECRET` et `CORS_ORIGINS` sont saisis dans les réglages de Render.
- Les secrets de production sont différents de ceux du développement et d'au moins 32 caractères.
- Les requêtes passent par SQLAlchemy (requêtes paramétrées) : pas de SQL construit à la main avec des données utilisateur.
- Les tests ne touchent que la base `eventcheck_test`.

## Alternatives écartées

| Sujet | Alternative | Pourquoi elle n'a pas été retenue |
|---|---|---|
| Mots de passe | Argon2 | Plus récent, mais bcrypt est plus répandu, simple à installer sur Render et suffisant ici |
| Sessions | Cookies de session côté serveur | Demandent un stockage partagé de sessions, inutile pour une API sans état |
| QR code | Simple identifiant de billet | Facile à deviner et à falsifier |
| QR code | Jeton aléatoire stocké en base | Un accès à la base à chaque vérification, et une colonne de plus ; le HMAC vérifie la signature sans base |
| Billet d'autrui | 403 | Révèle l'existence du billet |

## Conséquences et limites

- **Pas de révocation de jeton JWT** : un jeton volé reste valable jusqu'à son expiration (60 minutes). Pas de jeton de rafraîchissement non plus : l'utilisateur se reconnecte.
- **Pas de limitation du nombre de tentatives de connexion** : un attaquant pourrait essayer beaucoup de mots de passe. Amélioration possible : limiter les tentatives par IP ou par compte.
- **Le QR n'a pas de date d'expiration** : sa validité est portée par l'état du billet (`VALID` ou `USED`). Un QR photographié est donc utilisable une fois par celui qui scanne en premier.
- **Rotation des secrets** : changer `HMAC_SECRET` invalide tous les QR déjà émis, et changer `JWT_SECRET` déconnecte tout le monde.
- **Stockage du jeton côté navigateur** : le frontend le garde en `sessionStorage`. Il disparaît à la fermeture de l'onglet, mais reste lisible par du JavaScript (risque XSS si une faille de script existait).
- **Rôle choisi à l'inscription** : n'importe qui peut s'inscrire en `ORGANIZER`. Acceptable pour un projet étudiant ; en production, un administrateur validerait les comptes organisateurs.
- **Longueur du mot de passe** : 8 à 64 caractères et 72 octets maximum (limite de bcrypt). Au login, un mot de passe de plus de 72 octets est refusé (401 `INVALID_CREDENTIALS`) sans appeler bcrypt.
