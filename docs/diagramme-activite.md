# Diagramme d'activité : réservation anti-surbooking

```mermaid
flowchart TD
  A([Demande de réservation]) --> B[UPDATE : sold + 1 si sold < quota]
  B --> C{Une ligne modifiée ?}
  C -- Non --> D[Rollback] --> E([SoldOutError : 409])
  C -- Oui --> F[Préparer le billet VALID]
  F --> G[Commit : place et billet ensemble]
  G --> H{Contrainte violée ?}
  H -- Non --> I([Billet créé : 201])
  H -- Oui --> J[Rollback : la place est rendue]
  J --> K{Billet déjà existant ?}
  K -- Oui --> L([AlreadyBookedError : 409])
  K -- Non --> M([Autre erreur relancée])
```