# Diagramme de classes

```mermaid
classDiagram
  direction LR
  class User {
    +int id
    +str email
    +str password_hash
    +str role
  }
  class Event {
    +int id
    +int organizer_id
    +str title
    +Optional~str~ description
    +str location
    +datetime starts_at
    +bool is_outdoor
    +Optional~float~ latitude
    +Optional~float~ longitude
  }
  class TicketCategory {
    +int id
    +int event_id
    +str name
    +int quota
    +int sold
  }
  class Ticket {
    +int id
    +int user_id
    +int event_id
    +int category_id
    +str status
    +Optional~datetime~ used_at
    +datetime created_at
  }
  class ScanLog {
    +int id
    +Optional~int~ ticket_id
    +int event_id
    +int scanner_id
    +str result
    +datetime scanned_at
  }
  class WeatherCache {
    +int event_id
    +dict payload
    +datetime fetched_at
  }
  class TicketRepository {
    <<repository>>
    +book_ticket(user_id, category_id) Ticket
    +list_user_tickets(user_id) list
  }

  User "1" --> "0..*" Event : organise
  User "1" --> "0..*" Ticket : possède
  Event "1" *-- "0..*" TicketCategory : propose
  Event "1" --> "0..*" Ticket : concerne
  TicketCategory "1" --> "0..*" Ticket : classe
  Ticket "0..1" --> "0..*" ScanLog : trace
  Event "1" --> "0..*" ScanLog : journalise
  User "1" --> "0..*" ScanLog : scanne
  Event "1" --> "0..1" WeatherCache : met en cache
  TicketRepository ..> Ticket : crée
  TicketRepository ..> TicketCategory : met à jour
```

Contraintes : email unique ; (user_id, event_id) unique ; sold <= quota.