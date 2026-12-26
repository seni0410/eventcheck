# Diagramme d'états : billet

Un billet (table `tickets`, colonne `status`) n'a que deux états.

```mermaid
stateDiagram-v2
    [*] --> VALID : réservation réussie (la place et le billet sont validés ensemble)
    VALID --> USED : premier scan valide (use_ticket, rowcount = 1)
    VALID --> VALID : scan refusé (WRONG_EVENT), billet inchangé
    USED --> USED : nouveau scan (ALREADY_USED), billet inchangé
    USED --> [*] : état final
```

## Transitions

| De | Vers | Déclencheur | Code |
|---|---|---|---|
| (création) | `VALID` | Réservation d'une place par un participant | valeur par défaut de `Ticket.status`, `db.commit()` du service de réservation |
| `VALID` | `USED` | Scan d'un QR valide pour le bon événement | `UPDATE tickets SET status='USED', used_at=now() WHERE id=:id AND status='VALID'` |
| `USED` | `USED` | Nouveau scan du même billet | le `WHERE status='VALID'` ne trouve aucune ligne, résultat `ALREADY_USED` |
| `VALID` | `VALID` | Scan dans le mauvais événement | résultat `WRONG_EVENT`, aucune mise à jour du billet |

## Règles

- **Pas de retour en arrière** : un billet `USED` ne redevient jamais `VALID`.
- **Une seule transition possible** : `VALID` vers `USED`. Elle est atomique, donc deux scans simultanés ne peuvent pas la franchir tous les deux.
- **`used_at`** est vide tant que le billet est `VALID` et reçoit la date du premier scan.
- **Un seul billet par participant et par événement** (contrainte `uq_ticket_user_event`).
- Les scans qui n'ont aucun effet sur l'état (`ALREADY_USED`, `WRONG_EVENT`, `INVALID`) sont quand même enregistrés dans `scan_logs`.