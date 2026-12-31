# Rapport du Sprint 1

**Période** : 12 décembre au 26 décembre 2026
**Projet** : EventCheck (billetterie et contrôle d'accès par QR code)

Chaque membre rédige sa section. Chaque ligne renvoie à un ticket Jira, à une PR ou à un fichier du dépôt.

## Objectif du sprint

Mettre en place le socle technique (dépôt, base de données, CI, architecture), le backend principal et les premiers diagrammes UML.

## Bilan de l'équipe

| | Nombre |
|---|---|
| Tickets prévus au Sprint 1 | 21 |
| Terminés | 16 |
| Reportés au Sprint 2 | 5 |

**Reportés** : SCRUM-14 (déploiement Vercel, Render et Neon), SCRUM-23, SCRUM-28 et SCRUM-29 (frontend), SCRUM-30 (ce rapport).

*Source : Jira, état au 28 décembre 2026.*

---

## Ines Malika Bessam : backend FastAPI

### Terminé

| Ticket | Contenu | PR |
|---|---|---|
| SCRUM-16 | Inscription et connexion : bcrypt, jeton JWT | #15 |
| SCRUM-25, SCRUM-17 | API des événements et catégories, rôles et appartenance | #16 |
| SCRUM-31, SCRUM-40, SCRUM-42 | Réservation, QR code signé HMAC, tests unitaires et d'intégration | #17 |
| SCRUM-32, SCRUM-43 | Scan du QR code (atomique) et tests, dont un test de concurrence | #20 |
| SCRUM-36, SCRUM-41 | Client Open-Meteo (délai de 3 s, cache de 30 min) et tests | #21 |
| SCRUM-24 | Diagramme de déploiement | #22 |
| SCRUM-22 | Diagramme de séquence du scan QR | #23 |
| SCRUM-21 | Diagramme d'états du billet | #24 |
| SCRUM-47 | ADR sécurité | #25 |

Tests : 47 tests automatiques passent en local et en CI.

### Reporté au Sprint 2

- SCRUM-14 : déploiement « hello world » sur Vercel, Render et Neon. Avancement : la base Neon est prête (migrations appliquées, comptes de démo créés). L'API sur Render et le frontend sur Vercel ne sont pas encore déployés.
- SCRUM-50 : synchronisation des diagrammes avec le code.
- SCRUM-54 : répétition de l'audit.
- SCRUM-57 : rapport `SPRINT_2.md`.

### Difficultés et enseignements

- Le raccordement entre le code de la base et celui des routes a demandé plusieurs allers-retours de relecture.
- Un fichier de configuration mal placé avait causé des erreurs ; le chemin est maintenant corrigé.

---

## Sara Djenadi : base de données et CI

*À rédiger par Sara.*

---

## Sonia Khereddine : frontend

### Terminé

Travail réalisé sans ticket dédié :

- Installation des dépendances du frontend, préparation de l'environnement et sitemap UX.
- 14 Pull Requests de l'équipe relues et approuvées pendant le sprint (liste vérifiable sur GitHub).

Aucun ticket frontend n'a été livré avant la fin du sprint 1.

### Organisation

Inès et Sara ont commencé par le backend et la base de données. J'ai assuré des relectures pendant ce temps. J'ai ensuite démarré le frontend, avec les relectures de mes coéquipières.

### Reporté au Sprint 2

- SCRUM-23 : diagramme de cas d'utilisation.
- SCRUM-28 : liste et fiche des événements.
- SCRUM-29 : page de réservation.

### Difficultés et enseignements

- SCRUM-12 regroupait le squelette backend et frontend : il a été fermé alors que la partie React restait à faire. Nous créons désormais un ticket par partie.
- L'installation de l'environnement et la conception UX n'avaient pas de ticket. Ces travaux de préparation doivent être suivis dans Jira.

### Depuis la fin du sprint

- SCRUM-62 : squelette React fusionné (PR #27).
- SCRUM-63 : connexion et inscription fusionnées (PR #29).

---

## Ce que l'équipe change pour le Sprint 2


*À compléter ensemble.*