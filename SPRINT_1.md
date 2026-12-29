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

*À rédiger par Sonia.*

---

## Ce que l'équipe change pour le Sprint 2

*À compléter ensemble.*