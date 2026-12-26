# Diagramme de séquence : scan d'un QR code

Un organisateur scanne le QR code d'un participant à l'entrée de son événement.

```mermaid
sequenceDiagram
    actor O as Contrôleur (ORGANIZER)
    participant R as Route POST /scan
    participant S as services.scans.scan
    participant E as services.events.get_owned_event
    participant Q as core.qr.verify_qr_token
    participant P as repositories.scans
    participant DB as PostgreSQL

    O->>R: POST /scan {event_id, token} + jeton JWT
    R->>R: require_role("ORGANIZER") (401 ou 403 sinon)
    R->>S: scan(db, user, event_id, token)
    S->>E: get_owned_event(db, event_id, user)
    E-->>S: événement (sinon AppError 404 ou 403)
    S->>Q: verify_qr_token(token)
    Q-->>S: {ticket_id, event_id} ou None (signature HMAC invalide)

    alt token invalide ou billet introuvable
        Note over S: résultat = "INVALID" (ticket_id = null)
    else billet d'un autre événement
        Note over S: résultat = "WRONG_EVENT"
    else billet de cet événement
        S->>P: use_ticket(ticket_id)
        P->>DB: UPDATE tickets SET status='USED', used_at=now()<br/>WHERE id=:id AND status='VALID'
        DB-->>P: rowcount (1 ou 0)
        P-->>S: True ou False
        Note over S: True = "VALID", False = "ALREADY_USED"
    end

    S->>P: log_scan(ticket_id, event_id, user.id, résultat)
    P->>DB: INSERT INTO scan_logs
    P->>DB: COMMIT (valide aussi le passage en USED)
    P-->>S: ScanLog
    S-->>R: ScanLog
    R-->>O: 200 ScanOut
```

## Les quatre résultats possibles

| Résultat | Cas | ticket_id dans la réponse |
|---|---|---|
| `VALID` | Premier scan d'un billet valide de cet événement | l'identifiant du billet |
| `ALREADY_USED` | Le billet a déjà été scanné | l'identifiant du billet |
| `WRONG_EVENT` | Le billet existe mais appartient à un autre événement | l'identifiant du billet |
| `INVALID` | QR falsifié, illisible, ou billet introuvable | `null` |

Chaque scan, quel que soit le résultat, est enregistré dans `scan_logs`.

## Points de conception

- **Atomicité** : le `WHERE status = 'VALID'` de l'`UPDATE` laisse passer un seul scan si deux arrivent en même temps. Le perdant reçoit `ALREADY_USED`. Un test avec 5 requêtes simultanées le vérifie.
- **Une seule transaction** : le passage en `USED` et l'écriture du journal sont validés par le même `COMMIT`.
- **Signature** : le QR contient un jeton signé HMAC-SHA256. Un jeton modifié est rejeté avant tout accès à la base.
- **Droits** : seul l'organisateur propriétaire de l'événement peut scanner ses billets.